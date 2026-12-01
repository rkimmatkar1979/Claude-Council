#!/usr/bin/env python3
"""Deterministic calculator for the Consulting Council skill.

Agents must never do arithmetic in prose. Every number in a deliverable that
is computed (not quoted from a source) comes from this script, and every run
is appended to the engagement's calculation ledger with a stable ID that the
deliverable cites as [E:C-xxxxxx].

Usage:
  python3 calc.py OPERATION 'JSON' [--ledger PATH] [--label TEXT] [--basis A1,S2] [--by ROLE_SLUG]
  python3 calc.py OPERATION @inputs.json [...]
  python3 calc.py list

Standard library only. Output is JSON on stdout. Exit code 2 on bad input.
"""

from __future__ import annotations

import ast
import hashlib
import json
import math
import operator
import os
import statistics
import sys
from typing import Any, Callable

# --------------------------------------------------------------------------
# Safe expression evaluation
# --------------------------------------------------------------------------

_BIN_OPS: dict[type, Callable[[float, float], float]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.FloorDiv: operator.floordiv,
}
_UNARY_OPS: dict[type, Callable[[float], float]] = {ast.UAdd: operator.pos, ast.USub: operator.neg}
_FUNCS: dict[str, Callable[..., float]] = {
    "min": min,
    "max": max,
    "abs": abs,
    "round": round,
    "sqrt": math.sqrt,
    "log": math.log,
    "exp": math.exp,
    "ceil": math.ceil,
    "floor": math.floor,
}


class CalcError(ValueError):
    """Raised for invalid inputs. Reported as JSON with exit code 2."""


def safe_eval(expression: str, variables: dict[str, float]) -> float:
    """Evaluate an arithmetic expression with named variables, no code execution."""
    try:
        tree = ast.parse(expression, mode="eval")
    except SyntaxError as exc:
        raise CalcError(f"invalid expression: {exc.msg}") from exc

    def ev(node: ast.AST) -> float:
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) \
                and not isinstance(node.value, bool):
            return node.value
        if isinstance(node, ast.Name):
            if node.id not in variables:
                raise CalcError(f"unknown variable '{node.id}'")
            return _num(variables[node.id], node.id)
        if isinstance(node, ast.BinOp) and type(node.op) in _BIN_OPS:
            left, right = ev(node.left), ev(node.right)
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Mod)) and right == 0:
                raise CalcError("division by zero")
            if isinstance(node.op, ast.Pow) and abs(right) > 1000:
                raise CalcError("exponent too large")
            return _BIN_OPS[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPS:
            return _UNARY_OPS[type(node.op)](ev(node.operand))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) \
                and node.func.id in _FUNCS and not node.keywords:
            return _FUNCS[node.func.id](*[ev(a) for a in node.args])
        raise CalcError(f"unsupported syntax: {ast.dump(node)[:60]}")

    return ev(tree)


def _num(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise CalcError(f"'{name}' must be a number, got {value!r}")
    if not math.isfinite(value):
        raise CalcError(f"'{name}' must be finite")
    return value


def _req(inputs: dict, key: str) -> Any:
    if key not in inputs:
        raise CalcError(f"missing required input '{key}'")
    return inputs[key]


def _flows(inputs: dict) -> list[float]:
    flows = _req(inputs, "cashflows")
    if not isinstance(flows, list) or len(flows) < 2:
        raise CalcError("'cashflows' must be a list of at least 2 numbers (period 0 first)")
    return [_num(v, "cashflows") for v in flows]


# --------------------------------------------------------------------------
# Operations
# --------------------------------------------------------------------------

def op_expr(i: dict) -> dict:
    """Evaluate one expression. Inputs: expression, vars."""
    return {"value": safe_eval(_req(i, "expression"), i.get("vars", {}))}


def _npv(rate: float, flows: list[float]) -> float:
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def op_npv(i: dict) -> dict:
    """Net present value. Inputs: rate (e.g. 0.1), cashflows (period 0 first)."""
    rate = _num(_req(i, "rate"), "rate")
    if rate <= -1:
        raise CalcError("'rate' must be greater than -1")
    return {"npv": _npv(rate, _flows(i))}


def op_irr(i: dict) -> dict:
    """Internal rate of return by bisection. Inputs: cashflows."""
    flows = _flows(i)
    lo, hi = -0.9999, 10.0
    f_lo, f_hi = _npv(lo, flows), _npv(hi, flows)
    if f_lo * f_hi > 0:
        return {"irr": None, "note": "no sign change in NPV between -99.99% and 1000%; IRR undefined"}
    for _ in range(200):
        mid = (lo + hi) / 2
        f_mid = _npv(mid, flows)
        if abs(f_mid) < 1e-9:
            break
        if f_lo * f_mid < 0:
            hi = mid
        else:
            lo, f_lo = mid, f_mid
    return {"irr": (lo + hi) / 2}


def op_payback(i: dict) -> dict:
    """Payback period with linear interpolation. Inputs: cashflows, optional rate (discounted)."""
    flows = _flows(i)
    rate = i.get("rate")
    if rate is not None:
        rate = _num(rate, "rate")
        flows = [cf / (1 + rate) ** t for t, cf in enumerate(flows)]
    cumulative = 0.0
    for t, cf in enumerate(flows):
        previous = cumulative
        cumulative += cf
        if t > 0 and previous < 0 <= cumulative:
            return {"payback_periods": t - 1 + (-previous / cf), "discounted": rate is not None}
    return {"payback_periods": None, "discounted": rate is not None,
            "note": "investment not recovered within the cash-flow horizon"}


def op_breakeven(i: dict) -> dict:
    """Break-even volume. Inputs: fixed_costs, price, variable_cost (per unit)."""
    fixed = _num(_req(i, "fixed_costs"), "fixed_costs")
    price = _num(_req(i, "price"), "price")
    var = _num(_req(i, "variable_cost"), "variable_cost")
    margin = price - var
    if margin <= 0:
        return {"breakeven_units": None, "unit_margin": margin,
                "note": "price does not exceed variable cost; no break-even"}
    units = fixed / margin
    return {"unit_margin": margin, "breakeven_units": units, "breakeven_revenue": units * price}


def op_unit_economics(i: dict) -> dict:
    """SaaS/subscription unit economics.

    Inputs: arpu_monthly, gross_margin (0-1), monthly_churn (0-1), cac.
    """
    arpu = _num(_req(i, "arpu_monthly"), "arpu_monthly")
    gm = _num(_req(i, "gross_margin"), "gross_margin")
    churn = _num(_req(i, "monthly_churn"), "monthly_churn")
    cac = _num(_req(i, "cac"), "cac")
    if not 0 < churn <= 1:
        raise CalcError("'monthly_churn' must be in (0, 1]")
    if not 0 <= gm <= 1:
        raise CalcError("'gross_margin' must be in [0, 1]")
    monthly_contribution = arpu * gm
    ltv = monthly_contribution / churn
    out = {
        "monthly_contribution": monthly_contribution,
        "expected_lifetime_months": 1 / churn,
        "ltv": ltv,
        "ltv_to_cac": ltv / cac if cac else None,
        "cac_payback_months": cac / monthly_contribution if monthly_contribution else None,
    }
    return out


def op_roi(i: dict) -> dict:
    """Simple ROI. Inputs: gain (total benefit), cost."""
    gain = _num(_req(i, "gain"), "gain")
    cost = _num(_req(i, "cost"), "cost")
    if cost == 0:
        raise CalcError("'cost' must not be zero")
    return {"net_benefit": gain - cost, "roi": (gain - cost) / cost}


def op_tco(i: dict) -> dict:
    """Total cost of ownership per option.

    Inputs: years, options {name: {upfront, annual (number or list per year)}},
    optional rate for discounting (annual costs at end of each year).
    """
    years = int(_num(_req(i, "years"), "years"))
    if years < 1 or years > 50:
        raise CalcError("'years' must be between 1 and 50")
    rate = _num(i.get("rate", 0), "rate")
    options = _req(i, "options")
    if not isinstance(options, dict) or not options:
        raise CalcError("'options' must be a non-empty object")
    out: dict[str, dict] = {}
    for name, spec in options.items():
        upfront = _num(spec.get("upfront", 0), f"{name}.upfront")
        annual = spec.get("annual", 0)
        series = annual if isinstance(annual, list) else [annual] * years
        if len(series) != years:
            raise CalcError(f"'{name}.annual' list must have {years} values")
        series = [_num(v, f"{name}.annual") for v in series]
        nominal = upfront + sum(series)
        discounted = upfront + sum(c / (1 + rate) ** (t + 1) for t, c in enumerate(series))
        out[name] = {"nominal_total": nominal, "discounted_total": discounted}
    ranking = sorted(out, key=lambda n: out[n]["discounted_total"])
    return {"options": out, "cheapest": ranking[0], "ranking": ranking}


def op_scenarios(i: dict) -> dict:
    """Evaluate one expression under named scenarios.

    Inputs: expression, scenarios {name: {vars}}, optional shared vars.
    """
    expression = _req(i, "expression")
    shared = i.get("vars", {})
    scenarios = _req(i, "scenarios")
    return {"results": {name: safe_eval(expression, {**shared, **vals})
                        for name, vals in scenarios.items()}}


def op_sensitivity(i: dict) -> dict:
    """One-at-a-time sensitivity (tornado).

    Inputs: expression, base {vars}, vary {var: [low, high]},
    optional threshold (decision line, e.g. 0 for NPV).
    """
    expression = _req(i, "expression")
    base = _req(i, "base")
    vary = _req(i, "vary")
    threshold = i.get("threshold")
    base_value = safe_eval(expression, base)
    rows = []
    for var, bounds in vary.items():
        if var not in base:
            raise CalcError(f"'{var}' is in vary but not in base")
        if not isinstance(bounds, list) or len(bounds) != 2:
            raise CalcError(f"vary.{var} must be [low, high]")
        low = safe_eval(expression, {**base, var: bounds[0]})
        high = safe_eval(expression, {**base, var: bounds[1]})
        row = {"variable": var, "low_input": bounds[0], "high_input": bounds[1],
               "result_at_low": low, "result_at_high": high, "swing": abs(high - low)}
        if threshold is not None:
            t = _num(threshold, "threshold")
            # True when moving this input within its range flips the decision.
            row["crosses_threshold"] = (low >= t) != (base_value >= t) or \
                (high >= t) != (base_value >= t)
        rows.append(row)
    rows.sort(key=lambda r: r["swing"], reverse=True)
    return {"base_value": base_value, "tornado": rows,
            "most_sensitive": rows[0]["variable"] if rows else None}


def op_score_matrix(i: dict) -> dict:
    """Weighted decision matrix with weight-sensitivity check.

    Inputs: weights {criterion: weight} (any positive scale, normalized),
    scores {option: {criterion: score or [scores from several consultants]}},
    scores on a 1-5 scale. Lists are combined with the median.
    """
    weights = _req(i, "weights")
    scores = _req(i, "scores")
    if not weights or not scores:
        raise CalcError("'weights' and 'scores' must be non-empty")
    total_w = sum(_num(w, f"weights.{c}") for c, w in weights.items())
    if total_w <= 0:
        raise CalcError("weights must sum to a positive number")
    norm = {c: w / total_w for c, w in weights.items()}
    warnings = []
    if abs(total_w - 1) > 1e-6 and abs(total_w - 100) > 1e-6:
        warnings.append(f"weights summed to {total_w}; normalized to 1")

    combined: dict[str, dict[str, float]] = {}
    for option, crit_scores in scores.items():
        combined[option] = {}
        for c in norm:
            raw = crit_scores.get(c)
            if raw is None:
                raise CalcError(f"option '{option}' has no score for '{c}'")
            vals = raw if isinstance(raw, list) else [raw]
            vals = [v for v in vals if v is not None]
            if not vals:
                raise CalcError(f"option '{option}' has no usable score for '{c}'")
            for v in vals:
                if not 1 <= _num(v, f"{option}.{c}") <= 5:
                    raise CalcError(f"score for '{option}.{c}' must be between 1 and 5")
            combined[option][c] = statistics.median(vals)

    def totals(w: dict[str, float]) -> dict[str, float]:
        return {o: sum(combined[o][c] * w[c] for c in w) for o in combined}

    base_totals = totals(norm)
    ranking = sorted(base_totals, key=lambda o: base_totals[o], reverse=True)
    winner = ranking[0]
    margin = base_totals[winner] - base_totals[ranking[1]] if len(ranking) > 1 else None

    flips = []
    for c in norm:
        for delta in (-0.10, 0.10):
            shifted = dict(norm)
            shifted[c] = max(0.0, shifted[c] + delta)
            s = sum(shifted.values())
            shifted = {k: v / s for k, v in shifted.items()}
            t = totals(shifted)
            new_winner = max(t, key=lambda o: t[o])
            if new_winner != winner:
                flips.append({"criterion": c, "weight_change": f"{delta:+.0%}",
                              "new_winner": new_winner})
    return {
        "normalized_weights": norm,
        "combined_scores": combined,
        "weighted_totals": base_totals,
        "ranking": ranking,
        "winner": winner,
        "winning_margin": margin,
        "robust_to_10pt_weight_shifts": not flips,
        "weight_flips": flips,
        "warnings": warnings,
    }


def op_growth(i: dict) -> dict:
    """Compound growth projection. Inputs: start, rate (per period), periods."""
    start = _num(_req(i, "start"), "start")
    rate = _num(_req(i, "rate"), "rate")
    periods = int(_num(_req(i, "periods"), "periods"))
    if periods < 1 or periods > 600:
        raise CalcError("'periods' must be between 1 and 600")
    series = [start * (1 + rate) ** t for t in range(periods + 1)]
    return {"series": series, "final": series[-1]}


def op_cagr(i: dict) -> dict:
    """Compound annual growth rate. Inputs: start, end, periods."""
    start = _num(_req(i, "start"), "start")
    end = _num(_req(i, "end"), "end")
    periods = _num(_req(i, "periods"), "periods")
    if start <= 0 or end <= 0 or periods <= 0:
        raise CalcError("start, end and periods must be positive")
    return {"cagr": (end / start) ** (1 / periods) - 1}


def op_solve(i: dict) -> dict:
    """Break-even solver: find the value of one variable that makes an expression hit a target.

    Inputs: expression, vars (all other variables), solve_for, target (default 0),
    bounds [low, high]. Example: the licence price at which Assemble and Buy
    have equal 3-year net value. Uses bisection; the expression must cross the
    target between the bounds.
    """
    expression = _req(i, "expression")
    var = _req(i, "solve_for")
    target = _num(i.get("target", 0), "target")
    bounds = _req(i, "bounds")
    if not isinstance(bounds, list) or len(bounds) != 2:
        raise CalcError("'bounds' must be [low, high]")
    lo, hi = (_num(b, "bounds") for b in bounds)
    base = dict(i.get("vars", {}))

    def f(x: float) -> float:
        return safe_eval(expression, {**base, var: x}) - target

    f_lo, f_hi = f(lo), f(hi)
    if f_lo == 0:
        return {"solution": lo, "solve_for": var, "target": target}
    if f_hi == 0:
        return {"solution": hi, "solve_for": var, "target": target}
    if f_lo * f_hi > 0:
        return {"solution": None, "solve_for": var, "target": target,
                "note": "expression does not cross the target within the bounds",
                "value_at_low": f_lo + target, "value_at_high": f_hi + target}
    for _ in range(200):
        mid = (lo + hi) / 2
        f_mid = f(mid)
        if abs(f_mid) < 1e-9 or (hi - lo) < 1e-12:
            break
        if f_lo * f_mid < 0:
            hi = mid
        else:
            lo, f_lo = mid, f_mid
    return {"solution": (lo + hi) / 2, "solve_for": var, "target": target}


OPERATIONS: dict[str, Callable[[dict], dict]] = {
    "expr": op_expr,
    "npv": op_npv,
    "irr": op_irr,
    "payback": op_payback,
    "breakeven": op_breakeven,
    "unit_economics": op_unit_economics,
    "roi": op_roi,
    "tco": op_tco,
    "scenarios": op_scenarios,
    "sensitivity": op_sensitivity,
    "score_matrix": op_score_matrix,
    "growth": op_growth,
    "cagr": op_cagr,
    "solve": op_solve,
}

# --------------------------------------------------------------------------
# Ledger and CLI
# --------------------------------------------------------------------------


def _round(obj: Any) -> Any:
    if isinstance(obj, float):
        return round(obj, 6)
    if isinstance(obj, dict):
        return {k: _round(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_round(v) for v in obj]
    return obj


def calc_id(op: str, inputs: dict, label: str | None = None, by: str | None = None) -> str:
    """Stable ID: the same operation, inputs, label and author always give the same ID.

    Including the label and author means two calculations that happen to share
    inputs but mean different things get different IDs.
    """
    key = json.dumps({"op": op, "inputs": inputs, "label": label or "", "by": by or ""},
                     sort_keys=True, separators=(",", ":"))
    return "C-" + hashlib.sha1(key.encode()).hexdigest()[:6]


def run(op: str, inputs: dict, label: str | None = None,
        basis: list[str] | None = None, by: str | None = None) -> dict:
    if op not in OPERATIONS:
        raise CalcError(f"unknown operation '{op}'. Run 'calc.py list'.")
    if not isinstance(inputs, dict):
        raise CalcError("inputs must be a JSON object")
    result = _round(OPERATIONS[op](inputs))
    record = {"id": calc_id(op, inputs, label, by), "op": op, "label": label, "basis": basis or [],
              "inputs": inputs, "result": result}
    if by:
        record["by"] = by
    return record


def append_ledger(path: str, record: dict) -> None:
    """Append one JSON line. Single small O_APPEND writes are safe for parallel agents."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    line = (json.dumps(record, sort_keys=True) + "\n").encode()
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        os.write(fd, line)
    finally:
        os.close(fd)


def _parse_args(argv: list[str]) -> tuple[str, str | None, dict[str, str]]:
    if not argv:
        raise CalcError("usage: calc.py OPERATION 'JSON' [--ledger PATH] [--label TEXT] [--basis IDS]")
    op, rest = argv[0], argv[1:]
    payload = None
    flags: dict[str, str] = {}
    it = iter(rest)
    for arg in it:
        if arg in ("--ledger", "--label", "--basis", "--by"):
            try:
                flags[arg[2:]] = next(it)
            except StopIteration as exc:
                raise CalcError(f"{arg} needs a value") from exc
        elif payload is None:
            payload = arg
        else:
            raise CalcError(f"unexpected argument '{arg}'")
    return op, payload, flags


def main(argv: list[str]) -> int:
    try:
        op, payload, flags = _parse_args(argv)
        if op == "list":
            print(json.dumps({name: (fn.__doc__ or "").strip() for name, fn in OPERATIONS.items()},
                             indent=2))
            return 0
        if payload is None:
            raise CalcError("missing JSON inputs")
        if payload.startswith("@"):
            with open(payload[1:], encoding="utf-8") as fh:
                payload = fh.read()
        try:
            inputs = json.loads(payload)
        except json.JSONDecodeError as exc:
            raise CalcError(f"inputs are not valid JSON: {exc}") from exc
        basis = [b.strip() for b in flags.get("basis", "").split(",") if b.strip()]
        record = run(op, inputs, flags.get("label"), basis, flags.get("by"))
        if "ledger" in flags:
            append_ledger(flags["ledger"], record)
        print(json.dumps(record, indent=2, sort_keys=True))
        return 0
    except (CalcError, OverflowError, ZeroDivisionError, TypeError, OSError) as exc:
        print(json.dumps({"error": str(exc)}))
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

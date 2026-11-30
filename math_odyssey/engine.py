"""Pure-Python core engine for MathOdyssey (knowledge graph, diagnostic, AI tutor, math labs)."""

from __future__ import annotations

import math
from collections import deque
from fractions import Fraction
from typing import Any

from math_odyssey.curriculum import DIAGNOSTIC_QUESTIONS, MODULES, STAGES


def get_modules_by_stage(stage: str) -> list[dict[str, Any]]:
    """Return ordered list of modules belonging to the given stage."""
    return [m for m in MODULES.values() if m["stage"] == stage]


def get_dependents(module_id: str) -> list[str]:
    """Return module IDs that directly list `module_id` as a prerequisite."""
    return [
        mid
        for mid, mod in MODULES.items()
        if module_id in mod.get("prerequisites", [])
    ]


def get_prerequisite_chain(module_id: str) -> list[str]:
    """Return all ancestor prerequisite module IDs in topological (root-first) order."""
    if module_id not in MODULES:
        return []

    visited: set[str] = set()
    order: list[str] = []

    def dfs(curr: str) -> None:
        for prereq in MODULES[curr].get("prerequisites", []):
            if prereq in MODULES and prereq not in visited:
                visited.add(prereq)
                dfs(prereq)
                order.append(prereq)

    dfs(module_id)
    return order


def has_curriculum_cycle() -> bool:
    """Verify whether the prerequisite graph contains any cycle (should always be False)."""
    indegree = {mid: 0 for mid in MODULES}
    adj: dict[str, list[str]] = {mid: [] for mid in MODULES}
    for mid, mod in MODULES.items():
        for pre in mod.get("prerequisites", []):
            if pre in MODULES:
                adj[pre].append(mid)
                indegree[mid] += 1

    queue = deque([mid for mid, deg in indegree.items() if deg == 0])
    visited_count = 0
    while queue:
        node = queue.popleft()
        visited_count += 1
        for nxt in adj[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return visited_count != len(MODULES)


def get_module_mastery(
    module_id: str,
    solved_ids: set[str],
    challenge_solved_ids: set[str],
) -> float:
    """Return mastery ratio in [0.0, 1.0] for a single module."""
    mod = MODULES.get(module_id)
    if not mod:
        return 0.0
    practice = mod.get("practice", [])
    total = len(practice) + 1  # practice questions + 1 challenge question
    done = sum(1 for q in practice if q["id"] in solved_ids)
    if module_id in challenge_solved_ids:
        done += 1
    return done / total if total > 0 else 0.0


def calculate_stage_progress(
    solved_ids: set[str],
    challenge_solved_ids: set[str],
) -> dict[str, float]:
    """Compute [0.0, 1.0] progress for each curriculum stage."""
    progress: dict[str, float] = {}
    for stage in STAGES:
        mods = get_modules_by_stage(stage)
        if not mods:
            progress[stage] = 0.0
            continue
        total_mastery = sum(
            get_module_mastery(m["id"], solved_ids, challenge_solved_ids)
            for m in mods
        )
        progress[stage] = round(total_mastery / len(mods), 4)
    return progress


def evaluate_diagnostic(answers: dict[str, int]) -> dict[str, Any]:
    """
    Evaluate diagnostic quiz answers and recommend starting stage & module.

    Args:
        answers: Mapping of diagnostic question ID -> chosen option index.
    """
    stage_scores: dict[str, dict[str, int]] = {
        stage: {"correct": 0, "total": 0} for stage in STAGES
    }
    weak_modules: list[str] = []
    details: list[dict[str, Any]] = []

    for q in DIAGNOSTIC_QUESTIONS:
        stage = q["stage"]
        stage_scores[stage]["total"] += 1
        chosen = answers.get(q["id"])
        is_correct = chosen == q["answer_index"]
        if is_correct:
            stage_scores[stage]["correct"] += 1
        else:
            weak_modules.append(q["weak_concept_id"])
        details.append(
            {
                "question": q,
                "chosen_index": chosen,
                "is_correct": is_correct,
            }
        )

    # Recommend the earliest stage where accuracy < 100%, or Stage 4 if all passed.
    recommended_stage = STAGES[-1]
    for stage in STAGES:
        s = stage_scores[stage]
        if s["total"] > 0 and s["correct"] < s["total"]:
            recommended_stage = stage
            break

    # Pick the first weak module in the recommended stage, or first module in that stage.
    stage_mods = get_modules_by_stage(recommended_stage)
    recommended_module_id = stage_mods[0]["id"] if stage_mods else "mid_algebra"
    for w_id in weak_modules:
        if w_id in MODULES and MODULES[w_id]["stage"] == recommended_stage:
            recommended_module_id = w_id
            break

    total_correct = sum(s["correct"] for s in stage_scores.values())
    total_questions = sum(s["total"] for s in stage_scores.values())

    return {
        "total_correct": total_correct,
        "total_questions": total_questions,
        "stage_scores": stage_scores,
        "recommended_stage": recommended_stage,
        "recommended_module_id": recommended_module_id,
        "weak_modules": list(dict.fromkeys(weak_modules)),
        "details": details,
    }


def analyze_wrong_answer(
    module_id: str,
    question: dict[str, Any],
    chosen_index: int,
) -> dict[str, Any]:
    """
    Produce structured AI Tutor diagnostic feedback for an incorrect answer.
    """
    misconceptions = question.get("misconceptions", {})
    info = misconceptions.get(chosen_index)
    if info:
        reason = info["reason"]
        weak_concept_id = info.get("weak_concept_id", module_id)
    else:
        reason = "선택한 보기와 정답 사이의 전개 과정을 다시 점검해 보세요."
        weak_concept_id = question.get("weak_concept_id", module_id)

    weak_mod = MODULES.get(weak_concept_id, MODULES[module_id])
    prereq_chain = get_prerequisite_chain(module_id)

    return {
        "question_id": question.get("id", module_id),
        "module_id": module_id,
        "module_title": MODULES[module_id]["title"],
        "stage": MODULES[module_id]["stage"],
        "question_text": question["question"],
        "chosen_option": question["options"][chosen_index],
        "correct_option": question["options"][question["answer_index"]],
        "reason": reason,
        "explanation": question.get("explanation", ""),
        "weak_concept_id": weak_concept_id,
        "weak_concept_title": f"{weak_mod['stage']} · {weak_mod['title']}",
        "prereq_chain": prereq_chain,
    }


def build_study_recommendations(
    wrong_notes: list[dict[str, Any]],
    solved_ids: set[str],
    challenge_solved_ids: set[str],
) -> list[dict[str, str]]:
    """Generate prioritized study recommendations from wrong notes and mastery."""
    recommendations: list[dict[str, str]] = []
    seen_mods: set[str] = set()

    for note in reversed(wrong_notes):
        wid = note["weak_concept_id"]
        if wid in MODULES and wid not in seen_mods:
            seen_mods.add(wid)
            mod = MODULES[wid]
            recommendations.append(
                {
                    "module_id": wid,
                    "title": f"{mod['stage']} · {mod['title']}",
                    "reason": f"오답 노트 분석 결과 '{note['module_title']}'의 기초 개념 보완이 필요합니다.",
                }
            )

    if not recommendations:
        for mid, mod in MODULES.items():
            if get_module_mastery(mid, solved_ids, challenge_solved_ids) < 1.0:
                recommendations.append(
                    {
                        "module_id": mid,
                        "title": f"{mod['stage']} · {mod['title']}",
                        "reason": "아직 완료하지 않은 다음 학습 모듈입니다.",
                    }
                )
                if len(recommendations) >= 3:
                    break

    return recommendations[:4]


# =============================================================================
# Interactive Math Lab Numerical Computations
# =============================================================================

def linspace(start: float, stop: float, num: int) -> list[float]:
    """Pure Python linspace helper."""
    if num <= 1:
        return [float(start)]
    step = (stop - start) / (num - 1)
    return [start + i * step for i in range(num)]


def compute_linear_fn_data(a: float, b: float) -> dict[str, Any]:
    """Compute points and intercepts for y = a*x + b."""
    xs = linspace(-10.0, 10.0, 41)
    ys = [a * x + b for x in xs]
    x_intercept = (-b / a) if abs(a) > 1e-9 else None
    return {
        "xs": xs,
        "ys": ys,
        "x_intercept": x_intercept,
        "y_intercept": b,
    }


def compute_limit_data(a: float) -> dict[str, Any]:
    """Evaluate f(x) = (x^2 - a^2) / (x - a) around x = a."""
    offsets = [-1.0, -0.5, -0.1, -0.01, -0.001, 0.001, 0.01, 0.1, 0.5, 1.0]
    rows = []
    for d in offsets:
        x = a + d
        fx = (x * x - a * a) / (x - a)
        rows.append({"x": round(x, 4), "dx": d, "f(x)": round(fx, 4)})
    return {"limit_value": 2 * a, "table": rows}


def compute_derivative_data(x0: float) -> dict[str, Any]:
    """Compute f(x) = x^3 - 3x and tangent line at x0."""
    xs = linspace(-2.5, 2.5, 101)
    f_vals = [x**3 - 3 * x for x in xs]
    y0 = x0**3 - 3 * x0
    slope = 3 * (x0**2) - 3
    tangent_vals = [slope * (x - x0) + y0 for x in xs]
    return {
        "xs": xs,
        "f_vals": f_vals,
        "tangent_vals": tangent_vals,
        "x0": x0,
        "y0": y0,
        "slope": slope,
    }


def compute_riemann_sum(a: float, b: float, n: int) -> dict[str, Any]:
    """Compute midpoint Riemann sum and exact integral for f(x) = x^2 + 1 on [a, b]."""
    n = max(1, n)
    dx = (b - a) / n
    bars_x: list[float] = []
    bars_y: list[float] = []
    riemann = 0.0
    for i in range(n):
        mid = a + (i + 0.5) * dx
        val = mid * mid + 1.0
        bars_x.append(round(mid, 3))
        bars_y.append(val)
        riemann += val * dx
    exact = ((b**3 / 3.0) + b) - ((a**3 / 3.0) + a)
    return {
        "bars_x": bars_x,
        "bars_y": bars_y,
        "riemann_sum": riemann,
        "exact_integral": exact,
        "error": abs(exact - riemann),
    }


def compute_vector_ops(ax: float, ay: float, bx: float, by: float) -> dict[str, Any]:
    """Compute norms, dot product, angle, and sum for two 2D vectors."""
    norm_a = math.hypot(ax, ay)
    norm_b = math.hypot(bx, by)
    dot = ax * bx + ay * by
    cos_theta = dot / (norm_a * norm_b) if norm_a > 1e-9 and norm_b > 1e-9 else 0.0
    cos_theta = max(-1.0, min(1.0, cos_theta))
    angle_deg = math.degrees(math.acos(cos_theta)) if norm_a > 1e-9 and norm_b > 1e-9 else 0.0
    return {
        "norm_a": norm_a,
        "norm_b": norm_b,
        "dot": dot,
        "angle_deg": angle_deg,
        "sum_vec": (ax + bx, ay + by),
    }


def compute_normal_pdf(mu: float, sigma: float) -> dict[str, Any]:
    """Compute normal distribution PDF curve points."""
    sigma = max(0.2, sigma)
    xs = linspace(-8.0, 8.0, 161)
    coeff = 1.0 / (sigma * math.sqrt(2.0 * math.pi))
    ys = [coeff * math.exp(-0.5 * ((x - mu) / sigma) ** 2) for x in xs]
    return {"xs": xs, "ys": ys}


def compute_matrix_info(a: float, b: float, c: float, d: float) -> dict[str, Any]:
    """Compute determinant, trace, and real eigenvalues (if any) of a 2x2 matrix."""
    det = a * d - b * c
    trace = a + d
    disc = trace * trace - 4.0 * det
    if disc >= 0:
        sqrt_d = math.sqrt(disc)
        eigenvalues: tuple[complex | float, complex | float] = (
            (trace + sqrt_d) / 2.0,
            (trace - sqrt_d) / 2.0,
        )
        is_real = True
    else:
        sqrt_d = math.sqrt(-disc)
        eigenvalues = (
            complex(trace / 2.0, sqrt_d / 2.0),
            complex(trace / 2.0, -sqrt_d / 2.0),
        )
        is_real = False
    return {
        "det": det,
        "trace": trace,
        "discriminant": disc,
        "eigenvalues": eigenvalues,
        "is_real_eigen": is_real,
    }


def compute_ode_curve(k: float, y0: float, t_max: float = 5.0) -> dict[str, Any]:
    """Compute analytical solution y(t) = y0 * exp(k * t) and Euler step approximation."""
    steps = 50
    ts = linspace(0.0, t_max, steps + 1)
    exact = [y0 * math.exp(k * t) for t in ts]
    dt = t_max / steps
    euler = [y0]
    for _ in range(steps):
        euler.append(euler[-1] + k * euler[-1] * dt)
    return {"ts": ts, "exact": exact, "euler": euler}


def compute_heat_pde_profile(alpha: float, t: float) -> dict[str, Any]:
    """Compute 1D heat equation solution u(x,t) = sin(pi*x)*exp(-alpha*pi^2*t) + 0.5*sin(2*pi*x)*exp(-4*alpha*pi^2*t)."""
    xs = linspace(0.0, 1.0, 81)
    u0 = [math.sin(math.pi * x) + 0.5 * math.sin(2.0 * math.pi * x) for x in xs]
    ut = [
        math.sin(math.pi * x) * math.exp(-alpha * (math.pi**2) * t)
        + 0.5 * math.sin(2.0 * math.pi * x) * math.exp(-4.0 * alpha * (math.pi**2) * t)
        for x in xs
    ]
    return {"xs": xs, "initial": u0, "current": ut}


def compute_cayley_table_zn(n: int, op: str = "add") -> list[list[int]]:
    """Build addition or multiplication Cayley table for Z_n."""
    if op == "mul":
        return [[(i * j) % n for j in range(n)] for i in range(n)]
    return [[(i + j) % n for j in range(n)] for i in range(n)]


def compute_divisors_gcd_lcm(a: int, b: int) -> dict[str, Any]:
    """Compute divisors, common divisors, GCD, and LCM for two positive integers."""
    a_int = max(1, int(a))
    b_int = max(1, int(b))
    divs_a = [d for d in range(1, a_int + 1) if a_int % d == 0]
    divs_b = [d for d in range(1, b_int + 1) if b_int % d == 0]
    common = sorted(set(divs_a) & set(divs_b))
    gcd_val = math.gcd(a_int, b_int)
    lcm_val = (a_int * b_int) // gcd_val
    return {
        "divs_a": divs_a,
        "divs_b": divs_b,
        "common": common,
        "gcd": gcd_val,
        "lcm": lcm_val,
    }


def compute_fraction_op(
    n1: int, d1: int, n2: int, d2: int, op: str
) -> dict[str, Any]:
    """Perform exact arithmetic on two fractions n1/d1 and n2/d2."""
    f1 = Fraction(n1, max(1, d1))
    f2 = Fraction(n2, max(1, d2))
    if op == "+":
        res = f1 + f2
    elif op == "-":
        res = f1 - f2
    elif op == "*":
        res = f1 * f2
    elif op == "/":
        if f2 == 0:
            raise ZeroDivisionError("0으로 나눌 수 없습니다.")
        res = f1 / f2
    else:
        raise ValueError(f"Unsupported fraction op: {op}")
    return {
        "numerator": res.numerator,
        "denominator": res.denominator,
        "decimal": float(res),
    }


def compute_elem_area(shape: str, dim1: float, dim2: float = 0.0, dim3: float = 0.0) -> dict[str, float]:
    """Compute area/perimeter for elementary geometry shapes."""
    if shape == "triangle":
        return {"area": 0.5 * dim1 * dim2}
    if shape == "trapezoid":
        return {"area": 0.5 * (dim1 + dim2) * dim3}
    if shape == "circle":
        pi_approx = 3.14
        return {
            "circumference": 2.0 * pi_approx * dim1,
            "area": pi_approx * (dim1**2),
        }
    raise ValueError(f"Unknown shape: {shape}")


def compute_ratio_allocation(total: float, a: int, b: int) -> dict[str, float]:
    """Compute proportional allocation of `total` in ratio a:b and percentages."""
    denom = max(1, a + b)
    part_a = total * (a / denom)
    part_b = total * (b / denom)
    return {
        "part_a": part_a,
        "part_b": part_b,
        "pct_a": (a / denom) * 100.0,
        "pct_b": (b / denom) * 100.0,
    }

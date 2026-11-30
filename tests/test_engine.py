"""Unit tests for MathOdyssey curriculum integrity, core engine, and SVG visuals."""

from __future__ import annotations

import math
import unittest

from math_odyssey.curriculum import DIAGNOSTIC_QUESTIONS, MODULES, STAGES
from math_odyssey.engine import (
    analyze_wrong_answer,
    build_study_recommendations,
    calculate_stage_progress,
    compute_cayley_table_zn,
    compute_derivative_data,
    compute_divisors_gcd_lcm,
    compute_elem_area,
    compute_fraction_op,
    compute_heat_pde_profile,
    compute_limit_data,
    compute_linear_fn_data,
    compute_matrix_info,
    compute_ode_curve,
    compute_ratio_allocation,
    compute_riemann_sum,
    compute_vector_ops,
    evaluate_diagnostic,
    get_dependents,
    get_module_mastery,
    get_modules_by_stage,
    get_prerequisite_chain,
    has_curriculum_cycle,
)
from math_odyssey.visuals import (
    build_complex_plane_svg,
    build_elem_area_svg,
    build_fraction_bar_svg,
    build_knowledge_graph_svg,
    build_matrix_transform_svg,
    build_pythagoras_svg,
    build_topology_svg,
    build_trig_svg,
    build_vector_svg,
)


class CurriculumIntegrityTests(unittest.TestCase):
    def test_stages_and_modules_present(self) -> None:
        self.assertEqual(len(STAGES), 5)
        for stage in STAGES:
            mods = get_modules_by_stage(stage)
            self.assertGreaterEqual(len(mods), 4, f"{stage} should have at least 4 modules")

    def test_prerequisite_graph_is_valid_dag(self) -> None:
        for mid, mod in MODULES.items():
            for pre in mod["prerequisites"]:
                self.assertIn(pre, MODULES, f"{mid} references unknown prerequisite {pre}")
        self.assertFalse(has_curriculum_cycle())

    def test_questions_and_misconceptions_valid(self) -> None:
        for mid, mod in MODULES.items():
            for q in mod["practice"]:
                self.assertEqual(len(q["options"]), 4)
                self.assertIn(q["answer_index"], range(4))
                self.assertTrue(q["explanation"].strip())
                for idx in range(4):
                    if idx != q["answer_index"]:
                        self.assertIn(idx, q["misconceptions"], f"Missing misconception in {q['id']}")
                        weak_id = q["misconceptions"][idx]["weak_concept_id"]
                        self.assertIn(weak_id, MODULES, f"Unknown weak_concept_id {weak_id} in {mid}")

            ch = mod["challenge"]
            self.assertEqual(len(ch["options"]), 4)
            self.assertIn(ch["answer_index"], range(4))
            for idx in range(4):
                if idx != ch["answer_index"]:
                    self.assertIn(idx, ch["misconceptions"], f"Missing challenge misconception in {mid}")
                    self.assertIn(ch["misconceptions"][idx]["weak_concept_id"], MODULES)

    def test_diagnostic_questions_valid(self) -> None:
        self.assertEqual(len(DIAGNOSTIC_QUESTIONS), 10)
        for dq in DIAGNOSTIC_QUESTIONS:
            self.assertIn(dq["stage"], STAGES)
            self.assertIn(dq["module_id"], MODULES)
            self.assertIn(dq["weak_concept_id"], MODULES)
            self.assertIn(dq["answer_index"], range(len(dq["options"])))


class EngineLogicTests(unittest.TestCase):
    def test_prerequisite_chain_and_dependents(self) -> None:
        chain = get_prerequisite_chain("high_derivative")
        self.assertEqual(
            chain,
            [
                "elem_mixed_ops",
                "elem_fractions",
                "mid_algebra",
                "elem_ratio_proportion",
                "mid_linear_fn",
                "high_limit",
            ],
        )
        self.assertIn("high_integral", get_dependents("high_derivative"))

    def test_mastery_and_stage_progress(self) -> None:
        mod_id = "mid_algebra"
        p_ids = {q["id"] for q in MODULES[mod_id]["practice"]}
        self.assertAlmostEqual(get_module_mastery(mod_id, set(), set()), 0.0)
        self.assertAlmostEqual(get_module_mastery(mod_id, p_ids, {mod_id}), 1.0)

        progress = calculate_stage_progress(p_ids, {mod_id})
        self.assertGreater(progress["중등 수학"], 0.0)
        self.assertEqual(progress["심화 대학 수학"], 0.0)

    def test_diagnostic_evaluation_routing(self) -> None:
        all_right = {q["id"]: q["answer_index"] for q in DIAGNOSTIC_QUESTIONS}
        res_all = evaluate_diagnostic(all_right)
        self.assertEqual(res_all["total_correct"], 10)
        self.assertEqual(res_all["recommended_stage"], "심화 대학 수학")

        # Fail only Stage 2 (high school) questions
        partial = dict(all_right)
        for q in DIAGNOSTIC_QUESTIONS:
            if q["stage"] == "고등 수학":
                partial[q["id"]] = (q["answer_index"] + 1) % 4
        res_partial = evaluate_diagnostic(partial)
        self.assertEqual(res_partial["recommended_stage"], "고등 수학")
        self.assertEqual(res_partial["recommended_module_id"], "high_limit")

    def test_ai_tutor_analysis_and_recommendations(self) -> None:
        q = MODULES["high_derivative"]["practice"][1]
        note = analyze_wrong_answer("high_derivative", q, 1)
        self.assertEqual(note["weak_concept_id"], "high_limit")
        self.assertIn("2h", note["reason"])

        recs = build_study_recommendations([note], set(), set())
        self.assertEqual(recs[0]["module_id"], "high_limit")


class MathLabAndVisualTests(unittest.TestCase):
    def test_math_lab_computations(self) -> None:
        lin = compute_linear_fn_data(2.0, -4.0)
        self.assertAlmostEqual(lin["x_intercept"], 2.0)

        lim = compute_limit_data(3.0)
        self.assertAlmostEqual(lim["limit_value"], 6.0)

        deriv = compute_derivative_data(1.0)
        self.assertAlmostEqual(deriv["y0"], -2.0)
        self.assertAlmostEqual(deriv["slope"], 0.0)

        riem = compute_riemann_sum(0.0, 2.0, 100)
        self.assertAlmostEqual(riem["exact_integral"], 14.0 / 3.0, places=5)
        self.assertLess(riem["error"], 0.01)

        vec = compute_vector_ops(3.0, 0.0, 0.0, 4.0)
        self.assertAlmostEqual(vec["dot"], 0.0)
        self.assertAlmostEqual(vec["angle_deg"], 90.0)

        mat = compute_matrix_info(2.0, 1.0, 1.0, 2.0)
        self.assertAlmostEqual(mat["det"], 3.0)
        self.assertTrue(mat["is_real_eigen"])

        ode = compute_ode_curve(-0.5, 4.0, t_max=2.0)
        self.assertAlmostEqual(ode["exact"][-1], 4.0 * math.exp(-1.0), places=5)

        pde = compute_heat_pde_profile(0.1, 0.5)
        self.assertEqual(len(pde["xs"]), len(pde["current"]))

        z5 = compute_cayley_table_zn(5, "add")
        self.assertEqual(z5[3][2], 0)

        divs = compute_divisors_gcd_lcm(24, 36)
        self.assertEqual(divs["gcd"], 12)
        self.assertEqual(divs["lcm"], 72)

        frac = compute_fraction_op(3, 4, 2, 5, "/")
        self.assertEqual((frac["numerator"], frac["denominator"]), (15, 8))

        area = compute_elem_area("trapezoid", 4.0, 8.0, 5.0)
        self.assertAlmostEqual(area["area"], 30.0)

        ratio = compute_ratio_allocation(45.0, 4, 5)
        self.assertAlmostEqual(ratio["part_a"], 20.0)
        self.assertAlmostEqual(ratio["part_b"], 25.0)

    def test_svg_builders_produce_valid_svg(self) -> None:
        svgs = [
            build_knowledge_graph_svg(set(), set(), "elem_mixed_ops", {"mid_linear_fn"}),
            build_fraction_bar_svg(3, 4, 2, 5),
            build_elem_area_svg("triangle", 6.0, 4.0),
            build_elem_area_svg("circle", 5.0),
            build_pythagoras_svg(3.0, 4.0),
            build_trig_svg(45.0),
            build_vector_svg(1.0, 2.0, 3.0, -1.0),
            build_matrix_transform_svg(1.0, 1.0, 0.0, 2.0),
            build_complex_plane_svg(1.1, 45.0, 3),
            build_topology_svg(1),
        ]
        for s in svgs:
            self.assertTrue(s.startswith("<svg"))
            self.assertTrue(s.endswith("</svg>"))


if __name__ == "__main__":
    unittest.main()

"""Interactive math laboratory renderers for each curriculum module."""

from __future__ import annotations

import math

import pandas as pd
import streamlit as st

from math_odyssey.engine import (
    compute_cayley_table_zn,
    compute_derivative_data,
    compute_divisors_gcd_lcm,
    compute_elem_area,
    compute_fraction_op,
    compute_heat_pde_profile,
    compute_linear_fn_data,
    compute_limit_data,
    compute_matrix_info,
    compute_normal_pdf,
    compute_ode_curve,
    compute_ratio_allocation,
    compute_riemann_sum,
    compute_vector_ops,
    linspace,
)
from math_odyssey.visuals import (
    build_complex_plane_svg,
    build_elem_area_svg,
    build_fraction_bar_svg,
    build_matrix_transform_svg,
    build_pythagoras_svg,
    build_topology_svg,
    build_trig_svg,
    build_vector_svg,
)


def render_math_lab(lab_type: str, key_prefix: str) -> None:
    """Render an interactive visualization lab matching `lab_type`."""
    st.markdown("#### 🔬 인터랙티브 수학 실험실")

    if lab_type == "elem_divisors":
        c1, c2 = st.columns(2)
        a = c1.slider("첫 번째 수 A", 2, 48, 24, key=f"{key_prefix}_ea")
        b = c2.slider("두 번째 수 B", 2, 48, 36, key=f"{key_prefix}_eb")
        info = compute_divisors_gcd_lcm(a, b)
        m1, m2 = st.columns(2)
        m1.metric("최대공약수 (GCD)", str(info["gcd"]))
        m2.metric("최소공배수 (LCM)", str(info["lcm"]))
        st.write(f"- **{a}의 약수:** {', '.join(map(str, info['divs_a']))}")
        st.write(f"- **{b}의 약수:** {', '.join(map(str, info['divs_b']))}")
        st.success(f"공약수: {', '.join(map(str, info['common']))}")

    elif lab_type == "elem_fraction":
        c1, c2, c3 = st.columns([1, 1, 1])
        n1 = c1.slider("분자 1", 1, 9, 3, key=f"{key_prefix}_fn1")
        d1 = c1.slider("분모 1", 2, 10, 4, key=f"{key_prefix}_fd1")
        n2 = c2.slider("분자 2", 1, 9, 2, key=f"{key_prefix}_fn2")
        d2 = c2.slider("분모 2", 2, 10, 5, key=f"{key_prefix}_fd2")
        op = c3.radio("연산", ["+", "-", "*", "/"], horizontal=True, key=f"{key_prefix}_fop")
        res = compute_fraction_op(n1, d1, n2, d2, op)
        left, right = st.columns([1.2, 1])
        with left:
            st.markdown(build_fraction_bar_svg(n1, d1, n2, d2), unsafe_allow_html=True)
        with right:
            op_sym = {"+": "+", "-": "-", "*": r"\times", "/": r"\div"}[op]
            st.latex(
                rf"\frac{{{n1}}}{{{d1}}} {op_sym} \frac{{{n2}}}{{{d2}}} = \frac{{{res['numerator']}}}{{{res['denominator']}}}"
            )
            st.metric("소수 값", f"{res['decimal']:.4f}")

    elif lab_type == "elem_area":
        shape_label = st.radio(
            "도형 선택",
            ["삼각형", "사다리꼴", "원 (π≈3.14)"],
            horizontal=True,
            key=f"{key_prefix}_shape",
        )
        if shape_label == "삼각형":
            c1, c2 = st.columns(2)
            base = c1.slider("밑변 (cm)", 1.0, 12.0, 6.0, 0.5, key=f"{key_prefix}_tb")
            height = c2.slider("높이 (cm)", 1.0, 12.0, 4.0, 0.5, key=f"{key_prefix}_th")
            res = compute_elem_area("triangle", base, height)
            left, right = st.columns([1.2, 1])
            left.markdown(build_elem_area_svg("triangle", base, height), unsafe_allow_html=True)
            right.metric("삼각형 넓이", f"{res['area']:.2f} cm²")
        elif shape_label == "사다리꼴":
            c1, c2, c3 = st.columns(3)
            top = c1.slider("윗변 (cm)", 1.0, 10.0, 4.0, 0.5, key=f"{key_prefix}_zt")
            bot = c2.slider("아랫변 (cm)", 2.0, 12.0, 8.0, 0.5, key=f"{key_prefix}_zb")
            h = c3.slider("높이 (cm)", 1.0, 10.0, 5.0, 0.5, key=f"{key_prefix}_zh")
            res = compute_elem_area("trapezoid", top, bot, h)
            left, right = st.columns([1.2, 1])
            left.markdown(build_elem_area_svg("trapezoid", top, bot, h), unsafe_allow_html=True)
            right.metric("사다리꼴 넓이", f"{res['area']:.2f} cm²")
        else:
            r = st.slider("반지름 r (cm)", 1.0, 10.0, 5.0, 0.5, key=f"{key_prefix}_cr")
            res = compute_elem_area("circle", r)
            left, right = st.columns([1.2, 1])
            left.markdown(build_elem_area_svg("circle", r), unsafe_allow_html=True)
            right.metric("원주 (둘레)", f"{res['circumference']:.2f} cm")
            right.metric("원의 넓이", f"{res['area']:.2f} cm²")

    elif lab_type == "elem_ratio":
        c1, c2, c3 = st.columns(3)
        total = c1.slider("전체 양", 10, 200, 90, 5, key=f"{key_prefix}_rtot")
        ra = c2.slider("비 A", 1, 10, 4, key=f"{key_prefix}_ra")
        rb = c3.slider("비 B", 1, 10, 5, key=f"{key_prefix}_rb")
        res = compute_ratio_allocation(float(total), ra, rb)
        m1, m2 = st.columns(2)
        m1.metric(f"A의 몫 ({res['pct_a']:.1f}%)", f"{res['part_a']:.2f}")
        m2.metric(f"B의 몫 ({res['pct_b']:.1f}%)", f"{res['part_b']:.2f}")
        df = pd.DataFrame({"구분": ["A", "B"], "배분량": [res["part_a"], res["part_b"]]}).set_index("구분")
        st.bar_chart(df)

    elif lab_type == "linear_expr":
        col1, col2, col3 = st.columns(3)
        a = col1.slider("계수 a", -5, 5, 2, key=f"{key_prefix}_a")
        b = col2.slider("상수 b", -6, 6, 3, key=f"{key_prefix}_b")
        c = col3.slider("우변 c", -10, 10, 4, key=f"{key_prefix}_c")
        if a == 0:
            st.warning("a = 0이면 일차방정식이 되지 않습니다. 0이 아닌 값을 선택해 보세요.")
            return
        sol = b + c / a
        st.latex(rf"{a}(x - ({b})) = {c} \implies {a}x - {a * b} = {c} \implies x = {sol:.2f}")
        xs = linspace(sol - 5, sol + 5, 41)
        df = pd.DataFrame({"x": xs, "좌변 a(x-b)": [a * (x - b) for x in xs], "우변 c": [float(c)] * len(xs)})
        st.line_chart(df.set_index("x"))

    elif lab_type == "linear_fn":
        col1, col2 = st.columns(2)
        a = col1.slider("기울기 (a)", -5.0, 5.0, 2.0, 0.5, key=f"{key_prefix}_slope")
        b = col2.slider("y절편 (b)", -10.0, 10.0, 1.0, 0.5, key=f"{key_prefix}_intercept")
        data = compute_linear_fn_data(a, b)
        x_int = f"{data['x_intercept']:.2f}" if data["x_intercept"] is not None else "없음 (수평선)"
        m1, m2, m3 = st.columns(3)
        m1.metric("기울기", f"{a:.1f}")
        m2.metric("x절편", x_int)
        m3.metric("y절편", f"{b:.1f}")
        df = pd.DataFrame({"x": data["xs"], "y = ax + b": data["ys"]}).set_index("x")
        st.line_chart(df)

    elif lab_type == "pythagoras":
        col1, col2 = st.columns(2)
        a = col1.slider("밑변 a", 1.0, 12.0, 3.0, 0.5, key=f"{key_prefix}_pa")
        b = col2.slider("높이 b", 1.0, 12.0, 4.0, 0.5, key=f"{key_prefix}_pb")
        c = math.hypot(a, b)
        left, right = st.columns([1.2, 1])
        with left:
            st.markdown(build_pythagoras_svg(a, b), unsafe_allow_html=True)
        with right:
            st.metric("빗변 c", f"{c:.4f}")
            st.latex(rf"{a:.1f}^2 + {b:.1f}^2 = {a*a + b*b:.2f} = c^2")

    elif lab_type == "trig_basic":
        angle = st.slider("각도 θ (도)", 5, 85, 30, 5, key=f"{key_prefix}_ang")
        rad = math.radians(angle)
        left, right = st.columns([1.2, 1])
        with left:
            st.markdown(build_trig_svg(float(angle)), unsafe_allow_html=True)
        with right:
            st.metric("sin θ", f"{math.sin(rad):.4f}")
            st.metric("cos θ", f"{math.cos(rad):.4f}")
            st.metric("tan θ", f"{math.tan(rad):.4f}")
            st.caption(f"항등식 확인: sin²θ + cos²θ = {math.sin(rad)**2 + math.cos(rad)**2:.4f}")

    elif lab_type == "prob_basic":
        st.caption("4개의 변량을 조절하며 평균과 분산·표준편차의 변화를 관찰해 보세요.")
        cols = st.columns(4)
        vals = [
            cols[i].slider(f"x{i+1}", 0, 20, default, key=f"{key_prefix}_v{i}")
            for i, default in enumerate([2, 4, 6, 8])
        ]
        mean = sum(vals) / len(vals)
        var = sum((v - mean) ** 2 for v in vals) / len(vals)
        m1, m2, m3 = st.columns(3)
        m1.metric("평균 (m)", f"{mean:.2f}")
        m2.metric("분산 (σ²)", f"{var:.2f}")
        m3.metric("표준편차 (σ)", f"{math.sqrt(var):.2f}")
        df = pd.DataFrame({"자료": [f"x{i+1}" for i in range(4)], "값": vals}).set_index("자료")
        st.bar_chart(df)

    elif lab_type == "limit":
        a = st.slider("목표 지점 a", -4.0, 4.0, 2.0, 0.5, key=f"{key_prefix}_lim_a")
        st.latex(rf"\lim_{{x \to {a:.1f}}} \frac{{x^2 - ({a:.1f})^2}}{{x - ({a:.1f})}} = {2*a:.1f}")
        data = compute_limit_data(a)
        st.dataframe(pd.DataFrame(data["table"]), width="stretch", hide_index=True)

    elif lab_type == "derivative":
        x0 = st.slider("접점 x₀", -2.0, 2.0, 1.0, 0.1, key=f"{key_prefix}_x0")
        data = compute_derivative_data(x0)
        m1, m2 = st.columns(2)
        m1.metric("함숫값 f(x₀)", f"{data['y0']:.3f}")
        m2.metric("미분계수 f'(x₀) (접선 기울기)", f"{data['slope']:.3f}")
        df = pd.DataFrame(
            {
                "x": data["xs"],
                "f(x) = x³ - 3x": data["f_vals"],
                "접선": data["tangent_vals"],
            }
        ).set_index("x")
        st.line_chart(df)

    elif lab_type == "integral":
        col1, col2, col3 = st.columns(3)
        a = col1.slider("아래끝 a", 0.0, 2.0, 0.0, 0.5, key=f"{key_prefix}_ia")
        b = col2.slider("위끝 b", 1.0, 4.0, 2.0, 0.5, key=f"{key_prefix}_ib")
        n = col3.slider("직사각형 분할 수 n", 2, 40, 8, 2, key=f"{key_prefix}_in")
        if b <= a:
            st.warning("위끝 b는 아래끝 a보다 커야 합니다.")
            return
        data = compute_riemann_sum(a, b, n)
        m1, m2, m3 = st.columns(3)
        m1.metric("리만 근사합", f"{data['riemann_sum']:.4f}")
        m2.metric("정확한 정적분", f"{data['exact_integral']:.4f}")
        m3.metric("근사 오차", f"{data['error']:.4f}")
        df = pd.DataFrame({"x": data["bars_x"], "f(x)=x²+1": data["bars_y"]}).set_index("x")
        st.bar_chart(df)

    elif lab_type == "vector2d":
        c1, c2 = st.columns(2)
        ax = c1.slider("a₁", -5.0, 5.0, 3.0, 0.5, key=f"{key_prefix}_ax")
        ay = c1.slider("a₂", -5.0, 5.0, 2.0, 0.5, key=f"{key_prefix}_ay")
        bx = c2.slider("b₁", -5.0, 5.0, 1.0, 0.5, key=f"{key_prefix}_bx")
        by = c2.slider("b₂", -5.0, 5.0, 3.0, 0.5, key=f"{key_prefix}_by")
        ops = compute_vector_ops(ax, ay, bx, by)
        left, right = st.columns([1.2, 1])
        with left:
            st.markdown(build_vector_svg(ax, ay, bx, by), unsafe_allow_html=True)
        with right:
            st.metric("|a|", f"{ops['norm_a']:.3f}")
            st.metric("|b|", f"{ops['norm_b']:.3f}")
            st.metric("내적 a · b", f"{ops['dot']:.2f}")
            st.metric("두 벡터 사이각 θ", f"{ops['angle_deg']:.1f}°")

    elif lab_type == "normal_dist":
        c1, c2 = st.columns(2)
        mu = c1.slider("평균 m", -3.0, 3.0, 0.0, 0.5, key=f"{key_prefix}_mu")
        sigma = c2.slider("표준편차 σ", 0.5, 2.5, 1.0, 0.25, key=f"{key_prefix}_sig")
        data = compute_normal_pdf(mu, sigma)
        df = pd.DataFrame({"x": data["xs"], "확률밀도 f(x)": data["ys"]}).set_index("x")
        st.area_chart(df)

    elif lab_type == "multivar":
        c1, c2 = st.columns(2)
        x0 = c1.slider("x₀", -3.0, 3.0, 1.0, 0.5, key=f"{key_prefix}_mx")
        y0 = c2.slider("y₀", -3.0, 3.0, 1.0, 0.5, key=f"{key_prefix}_my")
        gx, gy = 2 * x0, 4 * y0
        mag = math.hypot(gx, gy)
        st.latex(
            rf"f(x, y) = x^2 + 2y^2 \implies \nabla f({x0:.1f}, {y0:.1f}) = ({gx:.1f},\ {gy:.1f}),\ |\nabla f| = {mag:.3f}"
        )
        xs = linspace(-3.0, 3.0, 61)
        df = pd.DataFrame({"x": xs, f"단면 f(x, y={y0:.1f})": [x * x + 2 * y0 * y0 for x in xs]}).set_index("x")
        st.line_chart(df)

    elif lab_type in ("matrix2d", "eigen"):
        c1, c2 = st.columns(2)
        a = c1.slider("a₁₁", -3.0, 3.0, 2.0, 0.5, key=f"{key_prefix}_m11")
        b = c2.slider("a₁₂", -3.0, 3.0, 1.0, 0.5, key=f"{key_prefix}_m12")
        c = c1.slider("a₂₁", -3.0, 3.0, 0.0, 0.5, key=f"{key_prefix}_m21")
        d = c2.slider("a₂₂", -3.0, 3.0, 1.5, 0.5, key=f"{key_prefix}_m22")
        info = compute_matrix_info(a, b, c, d)
        left, right = st.columns([1.2, 1])
        with left:
            st.markdown(build_matrix_transform_svg(a, b, c, d), unsafe_allow_html=True)
        with right:
            st.metric("행렬식 det(A)", f"{info['det']:.2f}")
            st.metric("대각합 tr(A)", f"{info['trace']:.2f}")
            l1, l2 = info["eigenvalues"]
            if info["is_real_eigen"]:
                st.success(f"실수 고유값: λ₁ = {l1:.2f}, λ₂ = {l2:.2f}")
            else:
                st.info(f"복소 고유값(회전 성분 포함): λ = {l1.real:.2f} ± {abs(l1.imag):.2f}i")

    elif lab_type == "ode":
        c1, c2 = st.columns(2)
        k = c1.slider("비율 상수 k (dy/dt = ky)", -1.5, 1.0, -0.5, 0.1, key=f"{key_prefix}_ode_k")
        y0 = c2.slider("초기값 y(0)", 1.0, 10.0, 5.0, 0.5, key=f"{key_prefix}_ode_y0")
        data = compute_ode_curve(k, y0)
        df = pd.DataFrame(
            {
                "t": data["ts"],
                "해석해 y₀e^(kt)": data["exact"],
                "오일러 수치근사": data["euler"],
            }
        ).set_index("t")
        st.line_chart(df)

    elif lab_type == "pde_heat":
        c1, c2 = st.columns(2)
        alpha = c1.slider("열확산 계수 α", 0.05, 0.5, 0.15, 0.05, key=f"{key_prefix}_alpha")
        t = c2.slider("시간 t", 0.0, 1.5, 0.2, 0.05, key=f"{key_prefix}_pde_t")
        data = compute_heat_pde_profile(alpha, t)
        df = pd.DataFrame(
            {
                "x": data["xs"],
                "초기 온도 분포 u(x,0)": data["initial"],
                f"t={t:.2f} 온도 분포": data["current"],
            }
        ).set_index("x")
        st.line_chart(df)

    elif lab_type == "complex_plane":
        c1, c2, c3 = st.columns(3)
        r = c1.slider("크기 r = |z|", 0.5, 1.5, 1.1, 0.1, key=f"{key_prefix}_cr")
        theta = c2.slider("편각 θ (도)", 0, 180, 45, 15, key=f"{key_prefix}_ct")
        n = c3.slider("거듭제곱 n", 1, 6, 3, 1, key=f"{key_prefix}_cn")
        st.markdown(build_complex_plane_svg(r, float(theta), n), unsafe_allow_html=True)

    elif lab_type == "group_zn":
        c1, c2 = st.columns(2)
        n = c1.slider("법(Modulus) n", 2, 8, 5, 1, key=f"{key_prefix}_zn")
        op_label = c2.radio("연산", ["덧셈 (+ mod n)", "곱셈 (× mod n)"], horizontal=True, key=f"{key_prefix}_zop")
        op = "add" if "덧셈" in op_label else "mul"
        table = compute_cayley_table_zn(n, op)
        is_prime = n > 1 and all(n % d != 0 for d in range(2, int(math.sqrt(n)) + 1))
        st.caption(f"ℤ_{n}은 소수 법이므로 **체(Field)**가 됩니다." if is_prime else f"ℤ_{n}은 합성수 법이므로 영인자가 존재하여 **체(Field)가 아닙니다**.")
        df = pd.DataFrame(table, index=[str(i) for i in range(n)], columns=[str(i) for i in range(n)])
        st.dataframe(df, width="stretch")

    elif lab_type == "topology_euler":
        genus = st.radio("곡면의 구멍 개수(종수 g)", [0, 1, 2], horizontal=True, key=f"{key_prefix}_genus")
        st.markdown(build_topology_svg(genus), unsafe_allow_html=True)

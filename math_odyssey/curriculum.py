"""Curriculum data, knowledge graph links, and 4-tier problem bank for MathOdyssey."""

from __future__ import annotations

from typing import Any

STAGES: list[str] = [
    "초등 수학 (4~6학년)",
    "중등 수학",
    "고등 수학",
    "대학 기초 수학",
    "심화 대학 수학",
]

STAGE_DESCRIPTIONS: dict[str, str] = {
    "초등 수학 (4~6학년)": "혼합계산, 약수와 배수, 분수·소수 연산, 다각형과 원의 넓이, 비와 비례식으로 중등 수학의 탄탄한 바탕을 만듭니다.",
    "중등 수학": "대수 기초, 일차함수, 피타고라스 정리, 삼각비, 확률과 통계로 수학적 직관의 토대를 다집니다.",
    "고등 수학": "극한·미분·적분의 해석학 기초와 벡터·확률분포로 변화와 불확실성을 모델링합니다.",
    "대학 기초 수학": "다변수 미적분, 선형대수학, 고유값, 상미분방정식으로 공학과 자연과학의 언어를 익힙니다.",
    "심화 대학 수학": "편미분방정식, 복소해석학, 추상대수학, 위상수학으로 현대 수학의 추상적 구조를 탐구합니다.",
}

MODULES: dict[str, dict[str, Any]] = {
    # =========================================================================
    # Stage 0: 초등 수학 (4~6학년)
    # =========================================================================
    "elem_mixed_ops": {
        "id": "elem_mixed_ops",
        "stage": "초등 수학 (4~6학년)",
        "title": "1. 혼합계산과 약수·배수",
        "category": "초4~5 · 수와 연산",
        "prerequisites": [],
        "lab_type": "elem_divisors",
        "summary": "덧셈·뺄셈·곱셈·나눗셈의 계산 순서를 익히고 약수·배수, 최대공약수와 최소공배수를 구합니다.",
        "concept_md": r"""
여러 가지 연산이 섞여 있을 때는 **정해진 순서**를 지켜 계산해야 결과가 하나로 결정됩니다.

- **혼합계산 순서**:
  1. 괄호 `( )` 안을 가장 먼저 계산합니다.
  2. 곱셈($\times$)과 나눗셈($\div$)을 앞에서부터 차례대로 계산합니다.
  3. 덧셈($+$)과 뺄셈($-$)을 앞에서부터 차례대로 계산합니다.
- **약수와 배수**: 어떤 수를 나누어떨어지게 하는 수를 **약수**, 어떤 수에 $1, 2, 3, \dots$을 곱한 수를 **배수**라고 합니다.
- **최대공약수(GCD) & 최소공배수(LCM)**: 두 수의 공통된 약수 중 가장 큰 수가 최대공약수, 공통된 배수 중 가장 작은 수가 최소공배수입니다.
""",
        "key_formulas": [
            r"\text{계산 순서: } () \longrightarrow \times, \div \longrightarrow +, -",
            r"a \times b = \gcd(a, b) \times \operatorname{lcm}(a, b)",
        ],
        "example": {
            "problem": r"$24 \div (2 + 4) \times 5 - 3$을 계산하시오.",
            "steps": [
                r"1. 괄호 안을 먼저 계산합니다: $2 + 4 = 6$",
                r"2. 나눗셈과 곱셈을 앞에서부터 계산합니다: $24 \div 6 = 4$, $4 \times 5 = 20$",
                r"3. 마지막으로 뺄셈을 계산합니다: $20 - 3 = 17$",
            ],
            "answer": r"$17$",
        },
        "practice": [
            {
                "id": "elem_mixed_ops_p1",
                "difficulty": "응용",
                "question": r"$18 + 12 \div 3 \times 2 - 5$의 계산 결과는?",
                "options": [r"$21$", r"$15$", r"$27$", r"$19$"],
                "answer_index": 0,
                "explanation": r"$12 \div 3 = 4$, $4 \times 2 = 8$이므로 $18 + 8 - 5 = 21$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"곱셈을 먼저($3 \times 2 = 6$) 한 뒤 나눗셈($12 \div 6 = 2$)을 해서 $18 + 2 - 5 = 15$가 되었습니다. 곱셈과 나눗셈은 **앞에서부터** 계산해야 합니다.",
                        "weak_concept_id": "elem_mixed_ops",
                    },
                    2: {
                        "reason": r"덧셈 $18+12=30$을 먼저 계산했습니다. 덧셈보다 나눗셈·곱셈이 우선입니다.",
                        "weak_concept_id": "elem_mixed_ops",
                    },
                    3: {
                        "reason": r"앞부분 계산을 $18 + 6 - 5$처럼 잘못 계산했습니다.",
                        "weak_concept_id": "elem_mixed_ops",
                    },
                },
            },
            {
                "id": "elem_mixed_ops_p2",
                "difficulty": "응용",
                "question": r"두 수 $24$와 $36$의 최대공약수와 최소공배수의 합은?",
                "options": [r"$84$", r"$72$", r"$12$", r"$96$"],
                "answer_index": 0,
                "explanation": r"$24$와 $36$의 최대공약수는 $12$, 최소공배수는 $72$이므로 합은 $12 + 72 = 84$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$72$는 최소공배수만 구한 값입니다. 최대공약수 $12$를 더해야 합니다.",
                        "weak_concept_id": "elem_mixed_ops",
                    },
                    2: {
                        "reason": r"$12$는 최대공약수만 구한 값입니다.",
                        "weak_concept_id": "elem_mixed_ops",
                    },
                    3: {
                        "reason": r"공약수를 $24$ 등으로 잘못 구해 합이 커졌습니다.",
                        "weak_concept_id": "elem_mixed_ops",
                    },
                },
            },
        ],
        "challenge": {
            "title": "최대공약수와 최소공배수의 곱의 원리",
            "proof_steps": [
                r"두 수 $A, B$의 최대공약수가 $G$이면 $A = G \times a$, $B = G \times b$ (단, $a, b$는 서로소)로 쓸 수 있습니다.",
                r"최소공배수 $L = G \times a \times b$이므로 $A \times B = (G \times a)(G \times b) = G \times (G \times a \times b) = G \times L$이 성립합니다.",
            ],
            "question": r"두 자연수의 최대공약수가 $6$, 최소공배수가 $90$이고, 두 수 중 하나가 $18$일 때 나머지 한 수는?",
            "options": [r"$30$", r"$24$", r"$45$", r"$15$"],
            "answer_index": 0,
            "explanation": r"$18 \times x = 6 \times 90 = 540$이므로 $x = 540 \div 18 = 30$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$90 - 18$ 등 덧셈/뺄셈 관계로 잘못 접근했습니다.",
                    "weak_concept_id": "elem_mixed_ops",
                },
                2: {
                    "reason": r"$90 \div 2$로 계산했습니다. $6 \times 90 = 18 \times x$ 관계를 이용해 보세요.",
                    "weak_concept_id": "elem_mixed_ops",
                },
                3: {
                    "reason": r"$90 \div 6 = 15$를 구한 것입니다.",
                    "weak_concept_id": "elem_mixed_ops",
                },
            },
        },
    },
    "elem_fractions": {
        "id": "elem_fractions",
        "stage": "초등 수학 (4~6학년)",
        "title": "2. 분수와 소수의 사칙연산",
        "category": "초5~6 · 분수와 소수",
        "prerequisites": ["elem_mixed_ops"],
        "lab_type": "elem_fraction",
        "summary": "약분·통분과 분수·소수의 곱셈과 나눗셈(역수 곱하기)의 원리를 익힙니다.",
        "concept_md": r"""
전체를 똑같이 나눈 부분의 크기를 나타낼 때 **분수**와 **소수**를 사용합니다.

- **약분과 통분**: 분모와 분자에 $0$이 아닌 같은 수를 곱하거나 나누어도 분수의 크기는 같습니다. 분수의 덧셈·뺄셈은 분모를 최소공배수로 **통분**한 뒤 분자끼리 계산합니다.
- **분수의 곱셈**: 분모는 분모끼리, 분자는 분자끼리 곱합니다.
  $$\frac{a}{b} \times \frac{c}{d} = \frac{a \times c}{b \times d}$$
- **분수의 나눗셈**: 나누는 분수의 분모와 분자를 바꾼 **역수**를 곱합니다.
  $$\frac{a}{b} \div \frac{c}{d} = \frac{a}{b} \times \frac{d}{c}$$
""",
        "key_formulas": [
            r"\frac{a}{b} + \frac{c}{d} = \frac{ad + bc}{bd}",
            r"\frac{a}{b} \div \frac{c}{d} = \frac{a}{b} \times \frac{d}{c}",
        ],
        "example": {
            "problem": r"$\frac{3}{4} \div \frac{2}{5}$를 계산하시오.",
            "steps": [
                r"1. 나눗셈을 곱셈으로 바꾸며 $\frac{2}{5}$를 역수 $\frac{5}{2}$로 바꿉니다.",
                r"2. $\frac{3}{4} \times \frac{5}{2} = \frac{3 \times 5}{4 \times 2} = \frac{15}{8} = 1\frac{7}{8}$",
            ],
            "answer": r"$\frac{15}{8}$ ($1\frac{7}{8}$)",
        },
        "practice": [
            {
                "id": "elem_fractions_p1",
                "difficulty": "응용",
                "question": r"$\frac{5}{6} - \frac{1}{4} + \frac{1}{3}$의 계산 결과는?",
                "options": [
                    r"$\frac{11}{12}$",
                    r"$\frac{5}{12}$",
                    r"$\frac{5}{5}$",
                    r"$\frac{7}{12}$",
                ],
                "answer_index": 0,
                "explanation": r"분모를 최소공배수 $12$로 통분하면 $\frac{10}{12} - \frac{3}{12} + \frac{4}{12} = \frac{11}{12}$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$\frac{1}{4} + \frac{1}{3}$을 먼저 더해 $\frac{10}{12} - \frac{7}{12}$로 계산했습니다. 덧셈과 뺄셈은 앞에서부터 차례로 계산해야 합니다.",
                        "weak_concept_id": "elem_mixed_ops",
                    },
                    2: {
                        "reason": r"분모끼리 더하고 빼는 방식으로 계산했습니다. 분수의 덧셈·뺄셈은 통분 후 분자만 계산합니다.",
                        "weak_concept_id": "elem_fractions",
                    },
                    3: {
                        "reason": r"통분할 때 분자에 같은 배수를 곱하는 과정에 실수가 있었습니다.",
                        "weak_concept_id": "elem_fractions",
                    },
                },
            },
            {
                "id": "elem_fractions_p2",
                "difficulty": "응용",
                "question": r"끈 $\frac{4}{5}\text{ m}$의 무게가 $1.2\text{ kg}$일 때, 이 끈 $1\text{ m}$의 무게는 몇 $\text{kg}$인가?",
                "options": [
                    r"$1.5\text{ kg}$",
                    r"$0.96\text{ kg}$",
                    r"$1.25\text{ kg}$",
                    r"$2.0\text{ kg}$",
                ],
                "answer_index": 0,
                "explanation": r"$1\text{ m}$의 무게는 $1.2 \div \frac{4}{5} = \frac{6}{5} \times \frac{5}{4} = \frac{6}{4} = 1.5\text{ kg}$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"나누는 대신 $1.2 \times \frac{4}{5} = 0.96$을 계산했습니다. $1\text{ m}$당 무게를 구하려면 전체 무게를 길이로 나누어야 합니다.",
                        "weak_concept_id": "elem_fractions",
                    },
                    2: {
                        "reason": r"$\frac{4}{5}$의 역수인 $\frac{5}{4} = 1.25$만 구하고 $1.2$를 곱하지 않았습니다.",
                        "weak_concept_id": "elem_fractions",
                    },
                    3: {
                        "reason": r"소수 $1.2$와 분수 $\frac{4}{5}$의 합($1.2+0.8=2.0$)을 구했습니다.",
                        "weak_concept_id": "elem_fractions",
                    },
                },
            },
        ],
        "challenge": {
            "title": "왜 $\\div \\frac{c}{d}$는 $\\times \\frac{d}{c}$와 같을까?",
            "proof_steps": [
                r"먼저 $\frac{a}{b} \div c$는 전체를 $c$등분하는 것이므로 $\frac{a}{b} \times \frac{1}{c}$입니다.",
                r"나누는 수가 $\frac{c}{d}$라면 $d$배 작은 조각으로 나누는 것이므로 몫은 $d$배 커집니다: $\left(\frac{a}{b} \div c\right) \times d = \frac{a}{b} \times \frac{d}{c}$.",
            ],
            "question": r"어떤 수에 $\frac{3}{4}$을 곱해야 할 것을 잘못하여 나누었더니 $\frac{8}{9}$가 되었습니다. 바르게 계산한 값은?",
            "options": [
                r"$\frac{1}{2}$",
                r"$\frac{2}{3}$",
                r"$\frac{32}{27}$",
                r"$\frac{3}{8}$",
            ],
            "answer_index": 0,
            "explanation": r"어떤 수를 $\square$라 하면 $\square \div \frac{3}{4} = \frac{8}{9} \implies \square = \frac{8}{9} \times \frac{3}{4} = \frac{2}{3}$입니다. 바르게 계산하면 $\frac{2}{3} \times \frac{3}{4} = \frac{1}{2}$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$\frac{2}{3}$는 구하려던 '어떤 수($\square$)'입니다. 문제에서는 바르게 계산한 결과($\square \times \frac{3}{4}$)를 물었습니다.",
                    "weak_concept_id": "elem_fractions",
                },
                2: {
                    "reason": r"어떤 수를 구할 때 $\frac{8}{9} \div \frac{3}{4}$로 거꾸로 나누었습니다.",
                    "weak_concept_id": "elem_fractions",
                },
                3: {
                    "reason": r"기약분수로 약분하거나 중간 곱셈에 착오가 있었습니다.",
                    "weak_concept_id": "elem_mixed_ops",
                },
            },
        },
    },
    "elem_shapes_area": {
        "id": "elem_shapes_area",
        "stage": "초등 수학 (4~6학년)",
        "title": "3. 다각형의 넓이와 원의 성질",
        "category": "초5~6 · 도형과 측정",
        "prerequisites": ["elem_mixed_ops"],
        "lab_type": "elem_area",
        "summary": "삼각형·평행사변형·사다리꼴의 넓이와 원주율(π), 원의 둘레·넓이, 직육면체의 부피를 다룹니다.",
        "concept_md": r"""
복잡한 도형의 넓이는 우리가 이미 아는 **직사각형의 넓이(가로 × 세로)**로 변형하여 구할 수 있습니다.

- **평행사변형의 넓이**: $(\text{밑변}) \times (\text{높이})$
- **삼각형의 넓이**: $\frac{1}{2} \times (\text{밑변}) \times (\text{높이})$ (평행사변형의 절반!)
- **사다리꼴의 넓이**: $\frac{1}{2} \times (\text{윗변} + \text{아랫변}) \times (\text{높이})$
- **원의 둘레와 넓이**: 원주율 $\pi \approx 3.14$에 대해
  $$\text{원주} = 2\pi r, \qquad \text{원의 넓이} = \pi r^2$$
""",
        "key_formulas": [
            r"\text{삼각형 넓이} = \frac{1}{2} \times \text{밑변} \times \text{높이}",
            r"\text{사다리꼴 넓이} = \frac{(\text{윗변} + \text{아랫변}) \times \text{높이}}{2}",
            r"\text{원주} = 2\pi r, \quad \text{원의 넓이} = \pi r^2",
        ],
        "example": {
            "problem": r"윗변이 $4\text{ cm}$, 아랫변이 $8\text{ cm}$, 높이가 $5\text{ cm}$인 사다리꼴의 넓이를 구하시오.",
            "steps": [
                r"1. 윗변과 아랫변의 합을 구합니다: $4 + 8 = 12\text{ cm}$",
                r"2. 높이를 곱한 뒤 $2$로 나눕니다: $(12 \times 5) \div 2 = 30\text{ cm}^2$",
            ],
            "answer": r"$30\text{ cm}^2$",
        },
        "practice": [
            {
                "id": "elem_shapes_area_p1",
                "difficulty": "응용",
                "question": r"반지름이 $5\text{ cm}$인 원의 넓이는? (단, 원주율은 $3.14$로 계산)",
                "options": [
                    r"$78.5\text{ cm}^2$",
                    r"$31.4\text{ cm}^2$",
                    r"$15.7\text{ cm}^2$",
                    r"$157\text{ cm}^2$",
                ],
                "answer_index": 0,
                "explanation": r"원의 넓이는 $(\text{반지름}) \times (\text{반지름}) \times 3.14 = 5 \times 5 \times 3.14 = 78.5\text{ cm}^2$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$31.4$는 반지름 $5\text{ cm}$인 원의 넓이가 아니라 **원주(둘레)**($2 \times 5 \times 3.14$)입니다.",
                        "weak_concept_id": "elem_shapes_area",
                    },
                    2: {
                        "reason": r"반지름을 한 번만 곱했습니다($5 \times 3.14$). 넓이는 반지름을 두 번 곱해야 합니다.",
                        "weak_concept_id": "elem_shapes_area",
                    },
                    3: {
                        "reason": r"반지름 대신 지름 $10$을 제곱하는 등 지름과 반지름을 혼동했습니다.",
                        "weak_concept_id": "elem_shapes_area",
                    },
                },
            },
            {
                "id": "elem_shapes_area_p2",
                "difficulty": "응용",
                "question": r"가로 $6\text{ cm}$, 세로 $4\text{ cm}$, 높이 $5\text{ cm}$인 직육면체의 부피는?",
                "options": [
                    r"$120\text{ cm}^3$",
                    r"$148\text{ cm}^3$",
                    r"$24\text{ cm}^3$",
                    r"$60\text{ cm}^3$",
                ],
                "answer_index": 0,
                "explanation": r"직육면체의 부피는 $\text{가로} \times \text{세로} \times \text{높이} = 6 \times 4 \times 5 = 120\text{ cm}^3$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$148$은 직육면체의 부피가 아니라 **겉넓이**($2(24 + 20 + 30)$)입니다.",
                        "weak_concept_id": "elem_shapes_area",
                    },
                    2: {
                        "reason": r"밑면의 넓이($6 \times 4 = 24$)만 구하고 높이를 곱하지 않았습니다.",
                        "weak_concept_id": "elem_shapes_area",
                    },
                    3: {
                        "reason": r"삼각기둥처럼 불필요하게 $2$로 나누었습니다.",
                        "weak_concept_id": "elem_shapes_area",
                    },
                },
            },
        ],
        "challenge": {
            "title": "원을 잘라 이어 붙여 직사각형으로 넓이 유도하기",
            "proof_steps": [
                r"원을 아주 작은 부채꼴들로 한없이 잘게 잘라 위아래로 번갈아 이어 붙이면 직사각형에 가까워집니다.",
                r"이 직사각형의 가로는 원주의 절반($\frac{1}{2} \times 2\pi r = \pi r$), 세로는 반지름($r$)이 됩니다.",
                r"따라서 $(\text{원의 넓이}) = (\pi r) \times r = \pi r^2$이 됩니다.",
            ],
            "question": r"넓이가 $42\text{ cm}^2$이고 높이가 $6\text{ cm}$인 삼각형의 밑변의 길이는?",
            "options": [r"$14\text{ cm}$", r"$7\text{ cm}$", r"$21\text{ cm}$", r"$12\text{ cm}$"],
            "answer_index": 0,
            "explanation": r"$\frac{1}{2} \times (\text{밑변}) \times 6 = 42 \implies 3 \times (\text{밑변}) = 42 \implies (\text{밑변}) = 14\text{ cm}$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$42 \div 6 = 7$은 평행사변형일 때의 밑변입니다. 삼각형은 넓이 공식에 $\div 2$가 있으므로 $2$배를 해 주어야 합니다.",
                    "weak_concept_id": "elem_shapes_area",
                },
                2: {
                    "reason": r"높이 $6$ 대신 $2$로 나누었습니다.",
                    "weak_concept_id": "elem_mixed_ops",
                },
                3: {
                    "reason": r"곱셈 역연산 과정에서 계산 실수가 있었습니다.",
                    "weak_concept_id": "elem_mixed_ops",
                },
            },
        },
    },
    "elem_ratio_proportion": {
        "id": "elem_ratio_proportion",
        "stage": "초등 수학 (4~6학년)",
        "title": "4. 비와 비율·비례식",
        "category": "초6 · 규칙성과 비례",
        "prerequisites": ["elem_fractions"],
        "lab_type": "elem_ratio",
        "summary": "두 수의 관계를 비와 백분율(%)로 표현하고, 비례식의 성질과 비례배분을 활용합니다.",
        "concept_md": r"""
두 양을 뺄셈이 아닌 **나눗셈**으로 비교할 때 **비**와 **비율**을 사용합니다.

- **비와 비율**: '$a$ 대 $b$'는 $a : b$로 쓰고, 이때 기준량 $b$에 대한 비교하는 양 $a$의 **비율**은 $\frac{a}{b}$입니다.
- **백분율 ($\%$)**: 기준량을 $100$으로 보았을 때의 비율로, $(\text{비율}) \times 100$에 $\%$를 붙입니다.
- **비례식의 성질**: 비율이 같은 두 비를 등호로 연결한 식 $a : b = c : d$에서는 항상 **외항의 곱과 내항의 곱이 같습니다**:
  $$a \times d = b \times c$$
- **비례배분**: 전체 $S$를 $a : b$로 나누면 각각 $S \times \frac{a}{a+b}$, $S \times \frac{b}{a+b}$가 됩니다.
""",
        "key_formulas": [
            r"\text{비율} = \frac{\text{비교하는 양}}{\text{기준량}}, \quad \text{백분율} = \text{비율} \times 100(\%)",
            r"a : b = c : d \iff a \times d = b \times c",
        ],
        "example": {
            "problem": r"비례식 $3 : 5 = 12 : \square$에서 $\square$의 값을 구하시오.",
            "steps": [
                r"1. 외항의 곱과 내항의 곱이 같음을 이용합니다: $3 \times \square = 5 \times 12$",
                r"2. $3 \times \square = 60 \implies \square = 60 \div 3 = 20$",
            ],
            "answer": r"$20$",
        },
        "practice": [
            {
                "id": "elem_ratio_proportion_p1",
                "difficulty": "응용",
                "question": r"정가가 $20{,}000$원인 가방을 $25\%$ 할인하여 판매할 때, 할인된 판매 가격은?",
                "options": [
                    r"$15{,}000$원",
                    r"$5{,}000$원",
                    r"$16{,}000$원",
                    r"$17{,}500$원",
                ],
                "answer_index": 0,
                "explanation": r"할인 금액은 $20000 \times 0.25 = 5000$원이므로 판매 가격은 $20000 - 5000 = 15000$원입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$5{,}000$원은 판매 가격이 아니라 **할인받는 금액**입니다. 정가에서 빼 주어야 합니다.",
                        "weak_concept_id": "elem_ratio_proportion",
                    },
                    2: {
                        "reason": r"$20\%$ 할인으로 계산했습니다.",
                        "weak_concept_id": "elem_ratio_proportion",
                    },
                    3: {
                        "reason": r"$25\%$를 $2500$원으로 잘못 계산했습니다.",
                        "weak_concept_id": "elem_fractions",
                    },
                },
            },
            {
                "id": "elem_ratio_proportion_p2",
                "difficulty": "응용",
                "question": r"사탕 $45$개를 민수와 지혜가 $4 : 5$로 비례배분할 때, 지혜가 받는 사탕의 개수는?",
                "options": [r"$25$개", r"$20$개", r"$9$개", r"$36$개"],
                "answer_index": 0,
                "explanation": r"전체를 $4+5=9$묶음으로 볼 때 지혜 몫은 $\frac{5}{9}$이므로 $45 \times \frac{5}{9} = 25$개입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$20$개는 지혜가 아니라 **민수**($45 \times \frac{4}{9}$)가 받는 개수입니다.",
                        "weak_concept_id": "elem_ratio_proportion",
                    },
                    2: {
                        "reason": r"$1$묶음당 사탕 개수($45 \div 9 = 5$)가 아니라 비율의 합 $9$를 답했습니다.",
                        "weak_concept_id": "elem_ratio_proportion",
                    },
                    3: {
                        "reason": r"분모를 $4+5=9$가 아니라 $5$로 잡거나 전체에서 $9$를 뺐습니다.",
                        "weak_concept_id": "elem_fractions",
                    },
                },
            },
        ],
        "challenge": {
            "title": "비례식 성질 $a:b = c:d \\implies ad = bc$의 분수 증명",
            "proof_steps": [
                r"두 비 $a:b$와 $c:d$의 비율이 같다는 것은 분수로 $\frac{a}{b} = \frac{c}{d}$라는 뜻입니다.",
                r"양변에 두 분모의 곱 $b \times d$를 곱해 통분하면 $a \times d = c \times b$가 되어 외항의 곱과 내항의 곱이 같아집니다.",
            ],
            "question": r"실제 거리가 $6\text{ km}$인 두 지점이 축척 $1 : 200{,}000$인 지도 위에서는 몇 $\text{cm}$로 나타나는가?",
            "options": [r"$3\text{ cm}$", r"$30\text{ cm}$", r"$0.3\text{ cm}$", r"$12\text{ cm}$"],
            "answer_index": 0,
            "explanation": r"$6\text{ km} = 600{,}000\text{ cm}$입니다. 비례식 $1 : 200{,}000 = x : 600{,}000$에서 $x = 3\text{ cm}$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$1\text{ km} = 100{,}000\text{ cm}$인데 $10{,}000$이 아니라 $1{,}000{,}000$으로 잘못 환산했습니다.",
                    "weak_concept_id": "elem_mixed_ops",
                },
                2: {
                    "reason": r"단위 환산 시 $0$을 하나 적게 붙였습니다($60{,}000\text{ cm}$).",
                    "weak_concept_id": "elem_mixed_ops",
                },
                3: {
                    "reason": r"$6 \times 2$로 계산했습니다. 실제 거리에서 축척 분모를 나누어야 합니다.",
                    "weak_concept_id": "elem_ratio_proportion",
                },
            },
        },
    },

    # =========================================================================
    # Stage 1: 중등 수학
    # =========================================================================
    "mid_algebra": {
        "id": "mid_algebra",
        "stage": "중등 수학",
        "title": "1. 문자와 식의 계산",
        "category": "대수 기초",
        "prerequisites": ["elem_mixed_ops", "elem_fractions"],
        "lab_type": "linear_expr",
        "summary": "미지수를 문자로 일반화하고, 동류항 정리와 일차방정식의 해법을 익힙니다.",
        "concept_md": r"""
수학의 첫 번째 도약은 **구체적인 수**에서 **문자(변수)**로 사고를 확장하는 것입니다.

- **항과 계수**: $3x^2 - 5x + 2$에서 $3, -5$는 각각 $x^2, x$의 **계수**, $2$는 **상수항**입니다.
- **동류항 정리**: 문자의 종류와 차수가 같은 항끼리 모아서 계수를 더하거나 뺍니다.
  $$(3x + 2) + (4x - 5) = 7x - 3$$
- **분배법칙과 등식의 성질**: $a(b + c) = ab + ac$를 이용해 괄호를 풀고, 등식의 양변에 같은 수를 더하거나 빼고(0이 아닌 수로) 곱하거나 나누어 해를 구합니다.
""",
        "key_formulas": [
            r"a(b + c) = ab + ac",
            r"ax + b = 0 \implies x = -\frac{b}{a} \quad (a \neq 0)",
            r"(x + a)(x + b) = x^2 + (a + b)x + ab",
        ],
        "example": {
            "problem": r"일차방정식 $3(2x - 1) - 2(x + 4) = 5$를 푸시오.",
            "steps": [
                r"1. 분배법칙으로 괄호를 전개합니다: $6x - 3 - 2x - 8 = 5$",
                r"2. 좌변의 동류항끼리 정리합니다: $4x - 11 = 5$",
                r"3. 상수항을 우변으로 이항합니다: $4x = 16$",
                r"4. 양변을 $4$로 나눕니다: $x = 4$",
            ],
            "answer": r"$x = 4$",
        },
        "practice": [
            {
                "id": "mid_algebra_p1",
                "difficulty": "응용",
                "question": r"식 $2(3x - 4) - (x - 5)$를 간단히 한 결과로 옳은 것은?",
                "options": [
                    r"$5x - 3$",
                    r"$5x - 13$",
                    r"$6x - 3$",
                    r"$5x + 3$",
                ],
                "answer_index": 0,
                "explanation": r"$2(3x - 4) - (x - 5) = 6x - 8 - x + 5 = 5x - 3$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$-(x - 5)$의 괄호를 풀 때 부호 분배를 놓쳐 $-8 - 5 = -13$으로 계산했습니다. 음수 기호는 괄호 안의 모든 항에 곱해야 합니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                    2: {
                        "reason": r"동류항 $6x$와 $-x$의 계산에서 계수 $1$을 빼지 않았습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                    3: {
                        "reason": r"상수항 $-8 + 5$의 부호를 반대로 계산했습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                },
            },
            {
                "id": "mid_algebra_p2",
                "difficulty": "응용",
                "question": r"방정식 $\frac{x - 1}{2} + \frac{x + 2}{3} = 3$의 해 $x$는?",
                "options": [
                    r"$x = 3$",
                    r"$x = \frac{17}{5}$",
                    r"$x = \frac{19}{5}$",
                    r"$x = 4$",
                ],
                "answer_index": 1,
                "explanation": r"양변에 최소공배수 $6$을 곱하면 $3(x-1) + 2(x+2) = 18 \implies 5x + 1 = 18 \implies x = \frac{17}{5}$입니다.",
                "misconceptions": {
                    0: {
                        "reason": r"우변의 상수 $3$에도 최소공배수 $6$을 곱해야 하는데 그대로 두거나 분자 계산에 착오가 있었습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                    2: {
                        "reason": r"$3(-1) + 2(2) = -3 + 4 = +1$을 $-1$로 잘못 계산해 $5x - 1 = 18$이 되었습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                    3: {
                        "reason": r"분모를 통분할 때 분자에 해당 배수를 곱하지 않았습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                },
            },
        ],
        "challenge": {
            "title": "항등식과 방정식의 구조적 구분",
            "proof_steps": [
                r"등식 $ax + b = 0$이 **모든 실수 $x$**에 대해 성립하려면 $x = 0$일 때 $b = 0$, $x = 1$일 때 $a + b = 0$이어야 합니다.",
                r"따라서 $a = 0, b = 0$일 때만 항등식이 되며, $a = 0, b \neq 0$이면 해가 존재하지 않습니다(불능).",
            ],
            "question": r"등식 $(k - 2)x + (m + 3) = 0$이 $x$의 값에 관계없이 항상 성립할 때, $k + m$의 값은?",
            "options": [r"$-1$", r"$1$", r"$5$", r"$-5$"],
            "answer_index": 0,
            "explanation": r"항등식이므로 $k - 2 = 0$이고 $m + 3 = 0$입니다. 따라서 $k = 2, m = -3$이므로 $k + m = -1$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$k=2, m=-3$의 부호를 반대로 합산했습니다.",
                    "weak_concept_id": "mid_algebra",
                },
                2: {
                    "reason": r"$m + 3 = 0$에서 $m = 3$으로 잘못 이항했습니다.",
                    "weak_concept_id": "mid_algebra",
                },
                3: {
                    "reason": r"$k - 2 = 0$에서 $k = -2$로 잘못 이항했습니다.",
                    "weak_concept_id": "mid_algebra",
                },
            },
        },
    },
    "mid_linear_fn": {
        "id": "mid_linear_fn",
        "stage": "중등 수학",
        "title": "2. 일차함수와 그래프",
        "category": "함수",
        "prerequisites": ["mid_algebra", "elem_ratio_proportion"],
        "lab_type": "linear_fn",
        "summary": "기울기와 y절편의 기하학적 의미를 이해하고 직선의 방정식을 그래프로 해석합니다.",
        "concept_md": r"""
두 변수 $x, y$ 사이에 $x$값이 정해질 때마다 $y$값이 오직 하나씩 대응할 때, $y$를 $x$의 **함수**라고 합니다.

- **일차함수의 꼴**: $y = ax + b \quad (a \neq 0)$
- **기울기 ($a$)**: $x$의 증가량에 대한 $y$의 증가량의 비율입니다.
  $$a = \frac{y_2 - y_1}{x_2 - x_1} = \frac{\Delta y}{\Delta x}$$
  이는 훗날 고등 수학 **미분(순간 변화율)**의 직접적인 출발점이 됩니다!
- **$y$절편 ($b$)**: 그래프가 $y$축과 만나는 점 $(0, b)$의 $y$좌표입니다.
""",
        "key_formulas": [
            r"y = ax + b \quad (a \neq 0)",
            r"\text{기울기 } a = \frac{y_2 - y_1}{x_2 - x_1}",
            r"x\text{절편} = -\frac{b}{a}, \quad y\text{절편} = b",
        ],
        "example": {
            "problem": r"두 점 $(1, 3)$과 $(4, 9)$를 지나는 일차함수의 식을 구하시오.",
            "steps": [
                r"1. 기울기 $a$를 구합니다: $a = \frac{9 - 3}{4 - 1} = \frac{6}{3} = 2$",
                r"2. $y = 2x + b$에 점 $(1, 3)$을 대입합니다: $3 = 2(1) + b \implies b = 1$",
                r"3. 따라서 구하는 일차함수는 $y = 2x + 1$입니다.",
            ],
            "answer": r"$y = 2x + 1$",
        },
        "practice": [
            {
                "id": "mid_linear_fn_p1",
                "difficulty": "응용",
                "question": r"일차함수 $y = -3x + 6$의 $x$절편과 $y$절편의 합은?",
                "options": [r"$8$", r"$4$", r"$-4$", r"$9$"],
                "answer_index": 0,
                "explanation": r"$x$절편은 $y=0$일 때 $0 = -3x + 6 \implies x = 2$이고, $y$절편은 $6$이므로 합은 $2 + 6 = 8$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$x$절편을 $-2$로 잘못 계산하여 $-2 + 6 = 4$가 되었습니다. $-3x + 6 = 0$을 이항하면 $3x = 6$입니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                    2: {
                        "reason": r"기울기 $-3$과 $x$절편 관련 부호를 혼동했습니다.",
                        "weak_concept_id": "mid_linear_fn",
                    },
                    3: {
                        "reason": r"기울기의 절댓값 $3$과 $y$절편 $6$을 더했습니다. $x$절편은 $y=0$을 대입해 구해야 합니다.",
                        "weak_concept_id": "mid_linear_fn",
                    },
                },
            },
            {
                "id": "mid_linear_fn_p2",
                "difficulty": "응용",
                "question": r"직선 $y = 2x - 1$과 평행하고 점 $(2, 7)$을 지나는 직선의 $y$절편은?",
                "options": [r"$3$", r"$5$", r"$-1$", r"$11$"],
                "answer_index": 0,
                "explanation": r"평행한 두 직선은 기울기가 같으므로 $y = 2x + b$입니다. $(2, 7)$을 대입하면 $7 = 4 + b \implies b = 3$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$7 - 2$로 계산하여 $x$좌표에 기울기를 곱하지 않았습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                    2: {
                        "reason": r"평행하면 기울기만 같고 $y$절편은 달라집니다.",
                        "weak_concept_id": "mid_linear_fn",
                    },
                    3: {
                        "reason": r"$7 = 2(2) + b$에서 이항 부호를 잘못 처리해 $7 + 4 = 11$로 계산했습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                },
            },
        ],
        "challenge": {
            "title": "두 직선의 수직 조건 유도",
            "proof_steps": [
                r"원점을 지나는 두 직선 $y = m_1 x$, $y = m_2 x$ 위의 점 $P(1, m_1)$, $Q(1, m_2)$를 잡습니다.",
                r"$\triangle OPQ$가 $\angle POQ = 90^\circ$인 직각삼각형이면 피타고라스 정리에 의해 $\overline{OP}^2 + \overline{OQ}^2 = \overline{PQ}^2$입니다.",
                r"$(1 + m_1^2) + (1 + m_2^2) = (m_1 - m_2)^2 \implies 2 + m_1^2 + m_2^2 = m_1^2 - 2m_1 m_2 + m_2^2 \implies m_1 m_2 = -1$이 성립합니다.",
            ],
            "question": r"직선 $y = \frac{1}{3}x + 2$에 수직이고 점 $(1, 5)$를 지나는 직선의 방정식은?",
            "options": [
                r"$y = -3x + 8$",
                r"$y = 3x + 2$",
                r"$y = -\frac{1}{3}x + \frac{16}{3}$",
                r"$y = -3x + 2$",
            ],
            "answer_index": 0,
            "explanation": r"수직인 직선의 기울기는 $\frac{1}{3} \cdot m = -1 \implies m = -3$입니다. $(1, 5)$를 대입하면 $5 = -3(1) + b \implies b = 8$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"수직 조건은 곱이 $-1$이어야 하므로 부호도 반대가 되어야 합니다.",
                    "weak_concept_id": "mid_linear_fn",
                },
                2: {
                    "reason": r"역수를 취하지 않고 부호만 바꾸었습니다.",
                    "weak_concept_id": "mid_linear_fn",
                },
                3: {
                    "reason": r"기울기는 맞았으나 기존 직선의 $y$절편 $2$를 그대로 사용했습니다.",
                    "weak_concept_id": "mid_algebra",
                },
            },
        },
    },
    "mid_pythagoras": {
        "id": "mid_pythagoras",
        "stage": "중등 수학",
        "title": "3. 피타고라스의 정리",
        "category": "도형",
        "prerequisites": ["mid_algebra", "elem_shapes_area"],
        "lab_type": "pythagoras",
        "summary": "직각삼각형의 세 변 사이의 관계와 좌표평면 위 두 점 사이의 거리를 다룹니다.",
        "concept_md": r"""
직각삼각형에서 직각을 낀 두 변의 길이를 $a, b$, 빗변의 길이를 $c$라 하면 다음 등식이 항상 성립합니다.

$$a^2 + b^2 = c^2$$

이 정리는 단순한 도형 공식을 넘어, 좌표평면의 두 점 $P(x_1, y_1), Q(x_2, y_2)$ 사이의 **유클리드 거리** 공식으로 확장됩니다:
$$\overline{PQ} = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$
""",
        "key_formulas": [
            r"a^2 + b^2 = c^2",
            r"d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}",
        ],
        "example": {
            "problem": r"빗변의 길이가 $13$이고 한 변의 길이가 $5$인 직각삼각형의 나머지 한 변의 길이를 구하시오.",
            "steps": [
                r"1. 피타고라스 정리 $a^2 + b^2 = c^2$에 $a = 5, c = 13$을 대입합니다.",
                r"2. $5^2 + b^2 = 13^2 \implies 25 + b^2 = 169$",
                r"3. $b^2 = 144$이고 $b > 0$이므로 $b = 12$입니다.",
            ],
            "answer": r"$12$",
        },
        "practice": [
            {
                "id": "mid_pythagoras_p1",
                "difficulty": "응용",
                "question": r"좌표평면 위의 두 점 $A(1, 2)$와 $B(7, 10)$ 사이의 거리는?",
                "options": [r"$10$", r"$14$", r"$8$", r"$\sqrt{14}$"],
                "answer_index": 0,
                "explanation": r"$\sqrt{(7-1)^2 + (10-2)^2} = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = \sqrt{100} = 10$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$|7-1| + |10-2| = 6 + 8 = 14$(맨해튼 거리)로 계산했습니다. 직선 거리는 제곱의 합의 제곱근입니다.",
                        "weak_concept_id": "mid_pythagoras",
                    },
                    2: {
                        "reason": r"$y$좌표의 차만 구했습니다.",
                        "weak_concept_id": "mid_pythagoras",
                    },
                    3: {
                        "reason": r"차이를 제곱하지 않고 더한 뒤 루트를 씌웠습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                },
            },
            {
                "id": "mid_pythagoras_p2",
                "difficulty": "응용",
                "question": r"한 변의 길이가 $4$인 정삼각형의 높이는?",
                "options": [r"$2\sqrt{3}$", r"$2\sqrt{2}$", r"$4\sqrt{3}$", r"$2$"],
                "answer_index": 0,
                "explanation": r"꼭짓점에서 밑변에 내린 수선은 밑변을 이등분하므로, $h^2 + 2^2 = 4^2 \implies h^2 = 12 \implies h = 2\sqrt{3}$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$4^2 - 2^2 = 12$를 $8$로 잘못 계산했습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                    2: {
                        "reason": r"높이 공식 $\frac{\sqrt{3}}{2}a$에서 $2$로 나누는 것을 빠뜨렸습니다.",
                        "weak_concept_id": "mid_pythagoras",
                    },
                    3: {
                        "reason": r"밑변의 절반 길이를 높이로 착각했습니다.",
                        "weak_concept_id": "mid_pythagoras",
                    },
                },
            },
        ],
        "challenge": {
            "title": "바스카라(Bhaskara)의 넓이 분할 증명",
            "proof_steps": [
                r"한 변의 길이가 $a+b$인 큰 정사각형 내부에 직각삼각형 $4$개를 대칭으로 배치하면 중앙에 한 변이 $c$인 정사각형이 생깁니다.",
                r"큰 정사각형의 넓이: $(a+b)^2 = 4 \cdot \left(\frac{1}{2}ab\right) + c^2$",
                r"전개하면 $a^2 + 2ab + b^2 = 2ab + c^2 \implies a^2 + b^2 = c^2$가 증명됩니다.",
            ],
            "question": r"가로, 세로, 높이가 각각 $3, 4, 12$인 직육면체의 가장 긴 대각선의 길이는?",
            "options": [r"$13$", r"$19$", r"$5\sqrt{5}$", r"$\sqrt{161}$"],
            "answer_index": 0,
            "explanation": r"밑면 대각선이 $\sqrt{3^2+4^2}=5$이고, 공간 대각선은 $\sqrt{5^2 + 12^2} = \sqrt{25+144} = 13$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"세 변의 길이를 단순 합산($3+4+12$)했습니다.",
                    "weak_concept_id": "mid_pythagoras",
                },
                2: {
                    "reason": r"피타고라스 정리를 $3$차원으로 확장할 때 $3^2+4^2+12^2 = 169$입니다.",
                    "weak_concept_id": "mid_pythagoras",
                },
                3: {
                    "reason": r"$3^2 + 4^2 = 25$가 아니라 $17$ 등으로 잘못 계산했습니다.",
                    "weak_concept_id": "mid_algebra",
                },
            },
        },
    },
    "mid_trig_basic": {
        "id": "mid_trig_basic",
        "stage": "중등 수학",
        "title": "4. 삼각비의 기초",
        "category": "도형",
        "prerequisites": ["mid_pythagoras"],
        "lab_type": "trig_basic",
        "summary": "직각삼각형의 닮음을 바탕으로 사인(sin), 코사인(cos), 탄젠트(tan)를 정의합니다.",
        "concept_md": r"""
직각삼각형에서 예각 $\theta$의 크기가 정해지면 삼각형의 크기와 무관하게 세 변의 길이 비율이 일정합니다(AA 닮음).

- $\sin\theta = \frac{\text{높이(대변)}}{\text{빗변}}$
- $\cos\theta = \frac{\text{밑변(인접변)}}{\text{빗변}}$
- $\tan\theta = \frac{\text{높이(대변)}}{\text{밑변(인접변)}} = \frac{\sin\theta}{\cos\theta}$

피타고라스 정리로부터 가장 중요한 항등식이 유도됩니다:
$$\sin^2\theta + \cos^2\theta = 1$$
""",
        "key_formulas": [
            r"\sin^2\theta + \cos^2\theta = 1",
            r"\tan\theta = \frac{\sin\theta}{\cos\theta}",
            r"\sin 30^\circ = \frac{1}{2}, \quad \sin 45^\circ = \frac{\sqrt{2}}{2}, \quad \sin 60^\circ = \frac{\sqrt{3}}{2}",
        ],
        "example": {
            "problem": r"예각 $\theta$에 대하여 $\sin\theta = \frac{3}{5}$일 때, $\cos\theta$와 $\tan\theta$를 구하시오.",
            "steps": [
                r"1. 빗변이 $5$, 높이가 $3$인 직각삼각형을 생각하면 밑변은 $\sqrt{5^2 - 3^2} = 4$입니다.",
                r"2. 따라서 $\cos\theta = \frac{4}{5}$입니다.",
                r"3. $\tan\theta = \frac{\text{높이}}{\text{밑변}} = \frac{3}{4}$입니다.",
            ],
            "answer": r"$\cos\theta = \frac{4}{5},\ \tan\theta = \frac{3}{4}$",
        },
        "practice": [
            {
                "id": "mid_trig_basic_p1",
                "difficulty": "응용",
                "question": r"$\sin 30^\circ \cdot \cos 60^\circ + \tan 45^\circ$의 값은?",
                "options": [
                    r"$\frac{5}{4}$",
                    r"$\frac{3}{2}$",
                    r"$1$",
                    r"$\frac{3}{4}$",
                ],
                "answer_index": 0,
                "explanation": r"$\frac{1}{2} \cdot \frac{1}{2} + 1 = \frac{1}{4} + 1 = \frac{5}{4}$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$\cos 60^\circ = \frac{1}{2}$인데 $\frac{\sqrt{3}}{2}$ 또는 $1$로 혼동했습니다.",
                        "weak_concept_id": "mid_trig_basic",
                    },
                    2: {
                        "reason": r"$\tan 45^\circ = 1$을 더하는 과정을 누락했거나 곱셈 결과를 $0$으로 처리했습니다.",
                        "weak_concept_id": "mid_trig_basic",
                    },
                    3: {
                        "reason": r"$\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$인데 뺄셈으로 계산했습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                },
            },
            {
                "id": "mid_trig_basic_p2",
                "difficulty": "응용",
                "question": r"밑변이 $10\text{ m}$이고 지면과 이루는 각이 $60^\circ$인 직각삼각형 모양 경사로의 높이는?",
                "options": [
                    r"$10\sqrt{3}\text{ m}$",
                    r"$\frac{10}{\sqrt{3}}\text{ m}$",
                    r"$20\text{ m}$",
                    r"$5\sqrt{3}\text{ m}$",
                ],
                "answer_index": 0,
                "explanation": r"$\tan 60^\circ = \frac{\text{높이}}{10} = \sqrt{3}$이므로 높이는 $10\sqrt{3}\text{ m}$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$\tan 60^\circ = \sqrt{3}$을 곱하는 대신 나누었습니다.",
                        "weak_concept_id": "mid_trig_basic",
                    },
                    2: {
                        "reason": r"빗변의 길이를 구한 것입니다($\cos 60^\circ = \frac{10}{\text{빗변}}$).",
                        "weak_concept_id": "mid_trig_basic",
                    },
                    3: {
                        "reason": r"$\sin 60^\circ = \frac{\sqrt{3}}{2}$을 밑변에 적용했습니다.",
                        "weak_concept_id": "mid_trig_basic",
                    },
                },
            },
        ],
        "challenge": {
            "title": "삼각형 넓이와 사인 법칙의 맹아",
            "proof_steps": [
                r"두 변의 길이가 $a, b$이고 끼인각이 $\theta$인 삼각형에서 변 $a$를 밑변으로 하면 높이는 $h = b\sin\theta$입니다.",
                r"따라서 넓이 $S = \frac{1}{2}ab\sin\theta$가 됩니다.",
            ],
            "question": r"두 변의 길이가 $6, 8$이고 끼인각이 $30^\circ$인 삼각형의 넓이는?",
            "options": [r"$12$", r"$24$", r"$12\sqrt{3}$", r"$48$"],
            "answer_index": 0,
            "explanation": r"$S = \frac{1}{2} \cdot 6 \cdot 8 \cdot \sin 30^\circ = 24 \cdot \frac{1}{2} = 12$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$\sin 30^\circ = \frac{1}{2}$을 곱하지 않고 직각삼각형처럼 계산했습니다.",
                    "weak_concept_id": "mid_trig_basic",
                },
                2: {
                    "reason": r"$\sin 30^\circ$ 대신 $\cos 30^\circ = \frac{\sqrt{3}}{2}$를 곱했습니다.",
                    "weak_concept_id": "mid_trig_basic",
                },
                3: {
                    "reason": r"삼각형 넓이의 $\frac{1}{2}$과 $\sin 30^\circ$를 모두 빠뜨렸습니다.",
                    "weak_concept_id": "mid_trig_basic",
                },
            },
        },
    },
    "mid_prob_stat": {
        "id": "mid_prob_stat",
        "stage": "중등 수학",
        "title": "5. 확률과 통계의 기초",
        "category": "확률과 통계",
        "prerequisites": ["mid_algebra", "elem_ratio_proportion"],
        "lab_type": "prob_basic",
        "summary": "경우의 수, 고전적 확률, 평균·분산·표준편차로 데이터를 요약하는 법을 배웁니다.",
        "concept_md": r"""
불확실한 사건을 수학적으로 다루기 위해 **경우의 수**와 **대푯값·산포도**를 사용합니다.

- **확률의 정의**: 표본공간의 모든 근원사건이 발생할 가능성이 같을 때,
  $$P(A) = \frac{n(A)}{n(S)}, \quad 0 \le P(A) \le 1$$
- **평균과 분산**: 자료 $x_1, \dots, x_n$의 평균이 $m$일 때, **편차** $(x_i - m)$의 합은 항상 $0$이므로 제곱의 평균인 **분산**을 사용합니다.
  $$\sigma^2 = \frac{1}{n}\sum_{i=1}^{n}(x_i - m)^2, \quad \sigma = \sqrt{\sigma^2}$$
""",
        "key_formulas": [
            r"P(A) = \frac{n(A)}{n(S)}, \quad P(A^c) = 1 - P(A)",
            r"\sigma^2 = \frac{1}{n}\sum_{i=1}^n (x_i - m)^2",
        ],
        "example": {
            "problem": r"자료 $\{2, 4, 6, 8\}$의 평균과 분산을 구하시오.",
            "steps": [
                r"1. 평균 $m = \frac{2+4+6+8}{4} = 5$",
                r"2. 편차: $-3, -1, 1, 3$",
                r"3. 분산 $\sigma^2 = \frac{(-3)^2 + (-1)^2 + 1^2 + 3^2}{4} = \frac{20}{4} = 5$",
            ],
            "answer": r"평균 $5$, 분산 $5$",
        },
        "practice": [
            {
                "id": "mid_prob_stat_p1",
                "difficulty": "응용",
                "question": r"서로 다른 두 개의 주사위를 동시에 던질 때, 나오는 두 눈의 합이 $7$일 확률은?",
                "options": [
                    r"$\frac{1}{6}$",
                    r"$\frac{1}{12}$",
                    r"$\frac{5}{36}$",
                    r"$\frac{7}{36}$",
                ],
                "answer_index": 0,
                "explanation": r"전체 경우의 수는 $36$가지, 합이 $7$인 경우는 $(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)$의 $6$가지이므로 $\frac{6}{36} = \frac{1}{6}$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"순서를 구분하지 않고 $3$가지로만 세었습니다. 서로 다른 두 주사위는 $(1,6)$과 $(6,1)$이 별개의 경우입니다.",
                        "weak_concept_id": "mid_prob_stat",
                    },
                    2: {
                        "reason": r"합이 $7$이 되는 순서쌍 중 한 가지를 누락했습니다.",
                        "weak_concept_id": "mid_prob_stat",
                    },
                    3: {
                        "reason": r"목표 합인 $7$을 그대로 분자에 넣었습니다.",
                        "weak_concept_id": "mid_prob_stat",
                    },
                },
            },
            {
                "id": "mid_prob_stat_p2",
                "difficulty": "응용",
                "question": r"다섯 개의 수 $3, 5, x, 9, 11$의 평균이 $7$일 때, 이 자료의 분산은?",
                "options": [r"$8$", r"$40$", r"$2\sqrt{2}$", r"$6$"],
                "answer_index": 0,
                "explanation": r"합이 $35$여야 하므로 $x = 7$입니다. 편차는 $-4, -2, 0, 2, 4$이고 편차 제곱의 평균은 $\frac{16+4+0+4+16}{5} = \frac{40}{5} = 8$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"편차 제곱의 합 $40$을 자료 개수 $5$로 나누지 않았습니다.",
                        "weak_concept_id": "mid_prob_stat",
                    },
                    2: {
                        "reason": r"$2\sqrt{2}$는 분산이 아니라 표준편차입니다.",
                        "weak_concept_id": "mid_prob_stat",
                    },
                    3: {
                        "reason": r"$x$의 값을 잘못 구해 편차 합이 $0$이 되지 않았습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                },
            },
        ],
        "challenge": {
            "title": "분산의 제곱 평균 공식 유도",
            "proof_steps": [
                r"$\sigma^2 = \frac{1}{n}\sum (x_i - m)^2 = \frac{1}{n}\sum (x_i^2 - 2mx_i + m^2)$",
                r"$= \frac{1}{n}\sum x_i^2 - 2m \left(\frac{1}{n}\sum x_i\right) + m^2 = \frac{1}{n}\sum x_i^2 - m^2$",
                r"즉, **(제곱의 평균) - (평균의 제곱)**으로 훨씬 빠르게 계산할 수 있습니다.",
            ],
            "question": r"어떤 자료의 평균이 $4$, 각 변량 제곱의 평균이 $25$일 때, 표준편차는?",
            "options": [r"$3$", r"$9$", r"$\sqrt{21}$", r"$21$"],
            "answer_index": 0,
            "explanation": r"분산 $\sigma^2 = 25 - 4^2 = 9$이므로 표준편차는 $\sqrt{9} = 3$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$9$는 분산입니다. 문제에서는 표준편차를 물었습니다.",
                    "weak_concept_id": "mid_prob_stat",
                },
                2: {
                    "reason": r"평균 $4$를 제곱하지 않고 $25 - 4 = 21$로 계산했습니다.",
                    "weak_concept_id": "mid_prob_stat",
                },
                3: {
                    "reason": r"평균을 제곱하지 않았고 루트도 씌우지 않았습니다.",
                    "weak_concept_id": "mid_prob_stat",
                },
            },
        },
    },

    # =========================================================================
    # Stage 2: 고등 수학
    # =========================================================================
    "high_limit": {
        "id": "high_limit",
        "stage": "고등 수학",
        "title": "1. 함수의 극한과 연속",
        "category": "수학II",
        "prerequisites": ["mid_linear_fn"],
        "lab_type": "limit",
        "summary": "무한히 가까워지는 상태(극한)를 엄밀히 이해하고 부정형 극한과 함수의 연속성을 판별합니다.",
        "concept_md": r"""
함수 $f(x)$에서 $x$가 $a$와 다른 값을 가지면서 $a$에 한없이 가까워질 때 $f(x)$가 일정한 값 $L$에 가까워지면:
$$\lim_{x \to a} f(x) = L$$

- **극한의 존재 조건**: 좌극한($x \to a^-$)과 우극한($x \to a^+$)이 모두 존재하고 서로 같아야 합니다.
- **함수의 연속**: $x = a$에서 연속이려면 세 가지가 모두 성립해야 합니다:
  1. $f(a)$가 정의됨
  2. $\lim_{x \to a} f(x)$가 존재함
  3. $\lim_{x \to a} f(x) = f(a)$
""",
        "key_formulas": [
            r"\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = L \iff \lim_{x \to a} f(x) = L",
            r"\lim_{x \to a} f(x) = f(a) \quad (\text{연속의 조건})",
        ],
        "example": {
            "problem": r"$\lim_{x \to 2} \frac{x^2 - 4}{x - 2}$의 값을 구하시오.",
            "steps": [
                r"1. $x = 2$를 대입하면 $\frac{0}{0}$ 꼴(부정형)입니다.",
                r"2. 분자를 인수분해합니다: $\frac{(x-2)(x+2)}{x-2}$",
                r"3. 극한에서는 $x \neq 2$이므로 약분 후 대입합니다: $\lim_{x \to 2} (x + 2) = 4$",
            ],
            "answer": r"$4$",
        },
        "practice": [
            {
                "id": "high_limit_p1",
                "difficulty": "응용",
                "question": r"$\lim_{x \to 3} \frac{x^2 - 2x - 3}{x - 3}$의 값은?",
                "options": [r"$4$", r"$0$", r"$2$", r"발산한다"],
                "answer_index": 0,
                "explanation": r"$\frac{(x-3)(x+1)}{x-3} = x + 1$ ($x \neq 3$)이므로 $\lim_{x \to 3}(x+1) = 4$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$\frac{0}{0}$ 꼴은 $0$이 아니라 인수분해 또는 유리화로 $0$이 되는 인수를 약분해야 합니다.",
                        "weak_concept_id": "high_limit",
                    },
                    2: {
                        "reason": r"분자 $x^2 - 2x - 3$의 인수분해에서 $(x-3)(x-1)$로 잘못 인수분해했습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                    3: {
                        "reason": r"분모만 $0$으로 가는 경우와 달리, 분자도 동시에 $0$으로 가므로 수렴할 수 있습니다.",
                        "weak_concept_id": "high_limit",
                    },
                },
            },
            {
                "id": "high_limit_p2",
                "difficulty": "응용",
                "question": r"함수 $f(x) = \begin{cases} \frac{x^2 - 1}{x - 1} & (x \neq 1) \\ k & (x = 1) \end{cases}$가 $x = 1$에서 연속일 때, $k$의 값은?",
                "options": [r"$2$", r"$1$", r"$0$", r"$-2$"],
                "answer_index": 0,
                "explanation": r"연속이려면 $f(1) = \lim_{x \to 1} f(x)$여야 하므로 $k = \lim_{x \to 1}(x+1) = 2$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$x = 1$에서의 함숫값이 $1$이어야 한다고 오해했습니다. 극한값과 같아야 연속입니다.",
                        "weak_concept_id": "high_limit",
                    },
                    2: {
                        "reason": r"$\frac{0}{0}$ 극한을 $0$으로 계산했습니다.",
                        "weak_concept_id": "high_limit",
                    },
                    3: {
                        "reason": r"인수분해 부호를 잘못 적용했습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                },
            },
        ],
        "challenge": {
            "title": "사잇값 정리(IVT)를 이용한 근의 존재 증명",
            "proof_steps": [
                r"함수 $f(x)$가 닫힌구간 $[a, b]$에서 연속이고 $f(a) \cdot f(b) < 0$이면, $f(a)$와 $f(b)$의 부호가 서로 다릅니다.",
                r"사잇값 정리에 의해 $f(a)$와 $f(b)$ 사이의 값인 $0$에 대해 $f(c) = 0$인 $c \in (a, b)$가 반드시 적어도 하나 존재합니다.",
            ],
            "question": r"방정식 $x^3 + x - 1 = 0$에 대해 사잇값 정리로 실근의 존재가 반드시 보장되는 구간은?",
            "options": [r"$(0, 1)$", r"$(1, 2)$", r"$(2, 3)$", r"$(-1, 0)$"],
            "answer_index": 0,
            "explanation": r"$f(x)=x^3+x-1$이라 하면 $f(0)=-1<0$, $f(1)=1>0$이므로 $(0, 1)$에 실근이 반드시 존재합니다. ($f'(x)=3x^2+1>0$이므로 전체 실수에서 유일한 실근입니다.)",
            "misconceptions": {
                1: {
                    "reason": r"$f(1)=1>0, f(2)=9>0$이므로 두 끝점의 부호가 같아 사잇값 정리로 근을 보장할 수 없습니다.",
                    "weak_concept_id": "high_limit",
                },
                2: {
                    "reason": r"$f(2)=9>0, f(3)=29>0$이므로 부호 변화가 없습니다.",
                    "weak_concept_id": "high_limit",
                },
                3: {
                    "reason": r"$f(-1)=-3<0, f(0)=-1<0$이므로 두 끝점이 모두 음수입니다.",
                    "weak_concept_id": "high_limit",
                },
            },
        },
    },
    "high_derivative": {
        "id": "high_derivative",
        "stage": "고등 수학",
        "title": "2. 미분계수와 도함수",
        "category": "미적분",
        "prerequisites": ["high_limit"],
        "lab_type": "derivative",
        "summary": "평균변화율의 극한으로 순간변화율(접선의 기울기)을 정의하고 함수의 증감과 극값을 분석합니다.",
        "concept_md": r"""
일차함수의 기울기 개념을 곡선으로 일반화한 것이 **미분**입니다. 두 점을 잇는 할선(평균변화율)의 간격 $\Delta x$를 $0$으로 극한 취하면 **접선의 기울기(미분계수)**가 됩니다.

$$f'(a) = \lim_{h \to 0} \frac{f(a+h) - f(a)}{h}$$

- **거듭제곱 미분법**: $(x^n)' = n x^{n-1}$
- **도함수의 활용**: $f'(x) > 0$인 구간에서 함수는 증가하고, $f'(x) = 0$ 전후로 부호가 바뀌면 **극댓값** 또는 **극솟값**을 갖습니다.
""",
        "key_formulas": [
            r"f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}",
            r"(x^n)' = n x^{n-1}",
            r"(f(x)g(x))' = f'(x)g(x) + f(x)g'(x)",
        ],
        "example": {
            "problem": r"곡선 $y = x^3 - 3x + 2$ 위의 점 $(2, 4)$에서의 접선의 방정식을 구하시오.",
            "steps": [
                r"1. 도함수를 구합니다: $y' = 3x^2 - 3$",
                r"2. $x = 2$에서의 접선의 기울기는 $y'(2) = 3(2)^2 - 3 = 9$입니다.",
                r"3. 기울기가 $9$이고 $(2, 4)$를 지나는 직선: $y - 4 = 9(x - 2) \implies y = 9x - 14$",
            ],
            "answer": r"$y = 9x - 14$",
        },
        "practice": [
            {
                "id": "high_derivative_p1",
                "difficulty": "응용",
                "question": r"함수 $f(x) = x^3 - 6x^2 + 9x + 1$이 극댓값을 갖는 $x$의 값은?",
                "options": [r"$x = 1$", r"$x = 3$", r"$x = 2$", r"$x = 0$"],
                "answer_index": 0,
                "explanation": r"$f'(x) = 3x^2 - 12x + 9 = 3(x-1)(x-3) = 0$에서 $x=1$ 좌우로 $f'$의 부호가 $+$에서 $-$로 바뀌므로 $x=1$에서 극대입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$x = 3$ 좌우에서는 $f'$의 부호가 $-$에서 $+$로 바뀌므로 극댓값이 아니라 **극솟값**을 갖습니다.",
                        "weak_concept_id": "high_derivative",
                    },
                    2: {
                        "reason": r"변곡점($f''(x) = 0$)과 극값을 혼동했습니다.",
                        "weak_concept_id": "high_derivative",
                    },
                    3: {
                        "reason": r"$f'(0) = 9 \neq 0$이므로 극값이 아닙니다.",
                        "weak_concept_id": "high_derivative",
                    },
                },
            },
            {
                "id": "high_derivative_p2",
                "difficulty": "응용",
                "question": r"$\lim_{h \to 0} \frac{f(1 + 2h) - f(1)}{h}$의 값을 $f'(1) = 5$일 때 구하면?",
                "options": [r"$10$", r"$5$", r"$\frac{5}{2}$", r"$2$"],
                "answer_index": 0,
                "explanation": r"$\lim_{h \to 0} 2 \cdot \frac{f(1 + 2h) - f(1)}{2h} = 2 f'(1) = 2 \times 5 = 10$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"분자의 증분이 $2h$이므로 분모의 $h$와 계수를 맞추기 위해 $2$를 곱해야 합니다.",
                        "weak_concept_id": "high_limit",
                    },
                    2: {
                        "reason": r"계수 $2$를 곱하는 대신 나누었습니다.",
                        "weak_concept_id": "high_limit",
                    },
                    3: {
                        "reason": r"$f'(1)$의 값인 $5$를 곱하지 않았습니다.",
                        "weak_concept_id": "high_derivative",
                    },
                },
            },
        ],
        "challenge": {
            "title": "곱의 미분법 $(fg)' = f'g + fg'$ 증명",
            "proof_steps": [
                r"$\frac{f(x+h)g(x+h) - f(x)g(x)}{h}$의 분자에 $f(x)g(x+h)$를 빼고 더합니다.",
                r"$= \frac{f(x+h)-f(x)}{h}g(x+h) + f(x)\frac{g(x+h)-g(x)}{h}$",
                r"$h \to 0$일 때 $g$가 연속이면 $g(x+h) \to g(x)$이므로 $f'(x)g(x) + f(x)g'(x)$가 성립합니다.",
            ],
            "question": r"다항함수 $f(x)$에 대해 $g(x) = (x^2 + 1)f(x)$이고 $f(1)=2, f'(1)=3$일 때 $g'(1)$의 값은?",
            "options": [r"$10$", r"$6$", r"$4$", r"$8$"],
            "answer_index": 0,
            "explanation": r"$g'(x) = 2x f(x) + (x^2+1)f'(x)$이므로 $g'(1) = 2(1)(2) + (2)(3) = 4 + 6 = 10$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"곱의 미분을 $(x^2+1)' f'(x) = 2x f'(x)$로 잘못 적용했습니다.",
                    "weak_concept_id": "high_derivative",
                },
                2: {
                    "reason": r"앞부분 $2x f(x)$만 계산하고 뒷부분을 빠뜨렸습니다.",
                    "weak_concept_id": "high_derivative",
                },
                3: {
                    "reason": r"$x^2+1$에 $x=1$을 대입한 값을 $1$로 잘못 계산했습니다.",
                    "weak_concept_id": "mid_algebra",
                },
            },
        },
    },
    "high_integral": {
        "id": "high_integral",
        "stage": "고등 수학",
        "title": "3. 정적분의 활용",
        "category": "미적분",
        "prerequisites": ["high_derivative"],
        "lab_type": "integral",
        "summary": "리만 합의 극한으로서의 정적분과 미적분학의 기본정리, 곡선 사이의 넓이를 다룹니다.",
        "concept_md": r"""
미분이 **순간의 변화율**을 다룬다면, 적분은 변화량의 **누적합(넓이, 이동거리, 부피)**을 다룹니다.

- **정적분의 정의 (구분구적법)**:
  $$\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{k=1}^{n} f(x_k)\,\Delta x$$
- **미적분학의 기본정리**: $F'(x) = f(x)$인 부정적분 $F$에 대하여
  $$\int_a^b f(x)\,dx = F(b) - F(a)$$
""",
        "key_formulas": [
            r"\int x^n \, dx = \frac{1}{n+1}x^{n+1} + C \quad (n \neq -1)",
            r"\int_a^b f(x)\,dx = F(b) - F(a)",
            r"\frac{d}{dx}\int_a^x f(t)\,dt = f(x)",
        ],
        "example": {
            "problem": r"정적분 $\int_0^2 (3x^2 + 2x)\,dx$의 값을 구하시오.",
            "steps": [
                r"1. 피적분함수의 한 부정적분은 $F(x) = x^3 + x^2$입니다.",
                r"2. 위끝 $2$와 아래끝 $0$을 대입합니다: $F(2) - F(0) = (2^3 + 2^2) - 0 = 8 + 4 = 12$.",
            ],
            "answer": r"$12$",
        },
        "practice": [
            {
                "id": "high_integral_p1",
                "difficulty": "응용",
                "question": r"포물선 $y = x^2$과 직선 $y = 2x$로 둘러싸인 도형의 넓이는?",
                "options": [
                    r"$\frac{4}{3}$",
                    r"$\frac{8}{3}$",
                    r"$2$",
                    r"$\frac{2}{3}$",
                ],
                "answer_index": 0,
                "explanation": r"교점은 $x^2 = 2x \implies x = 0, 2$입니다. 구간 $[0,2]$에서 $2x \ge x^2$이므로 넓이는 $\int_0^2 (2x - x^2)\,dx = \left[x^2 - \frac{x^3}{3}\right]_0^2 = 4 - \frac{8}{3} = \frac{4}{3}$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$x^2$만 적분한 값 $\frac{8}{3}$을 선택했습니다. 두 곡선 사이의 넓이는 위 함수에서 아래 함수를 빼서 적분해야 합니다.",
                        "weak_concept_id": "high_integral",
                    },
                    2: {
                        "reason": r"삼각형처럼 직선 근사하거나 적분 지수 $+1$을 빠뜨렸습니다.",
                        "weak_concept_id": "high_integral",
                    },
                    3: {
                        "reason": r"$\frac{1}{6}|\beta - \alpha|^3$ 공식을 쓸 때 $2^3 = 8$ 대신 $4$를 대입했습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                },
            },
            {
                "id": "high_integral_p2",
                "difficulty": "응용",
                "question": r"함수 $F(x) = \int_1^x (3t^2 - 4t)\,dt$일 때, $F'(2)$의 값은?",
                "options": [r"$4$", r"$0$", r"$8$", r"$12$"],
                "answer_index": 0,
                "explanation": r"미적분학의 기본정리에 의해 $F'(x) = 3x^2 - 4x$이므로 $F'(2) = 3(4) - 4(2) = 4$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$x=1$이 아니라 $x=2$를 대입해야 합니다.",
                        "weak_concept_id": "high_integral",
                    },
                    2: {
                        "reason": r"정적분 값 $F(2)$를 구해버렸습니다($[t^3-2t^2]_1^2 = 0 - (-1) = 1$). 미분과 적분의 역관계를 확인하세요.",
                        "weak_concept_id": "high_derivative",
                    },
                    3: {
                        "reason": r"$3(2)^2 = 12$에서 $-4(2)$를 빼지 않았습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                },
            },
        ],
        "challenge": {
            "title": "미적분학의 기본정리 I 직관적 증명",
            "proof_steps": [
                r"넓이 함수 $A(x) = \int_a^x f(t)\,dt$를 생각할 때, $A(x+h) - A(x) = \int_x^{x+h} f(t)\,dt$입니다.",
                r"$f$가 연속이면 구간 $[x, x+h]$에서의 최솟값 $m$과 최댓값 $M$에 대해 $mh \le A(x+h) - A(x) \le Mh$가 성립합니다.",
                r"양변을 $h$로 나누고 $h \to 0$을 취하면 조임 정리에 의해 $m, M \to f(x)$이므로 $A'(x) = f(x)$입니다.",
            ],
            "question": r"$\lim_{x \to 2} \frac{1}{x - 2} \int_2^x (t^3 + 1)\,dt$의 값은?",
            "options": [r"$9$", r"$0$", r"$12$", r"$8$"],
            "answer_index": 0,
            "explanation": r"$F(t)$를 $t^3+1$의 부정적분이라 하면 주어진 식은 $\lim_{x \to 2} \frac{F(x) - F(2)}{x - 2} = F'(2) = 2^3 + 1 = 9$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$\frac{0}{0}$ 꼴이므로 미분계수의 정의로 해석해야 합니다.",
                    "weak_concept_id": "high_limit",
                },
                2: {
                    "reason": r"피적분함수 $t^3+1$을 한 번 더 미분($3t^2$)해 대입했습니다.",
                    "weak_concept_id": "high_derivative",
                },
                3: {
                    "reason": r"$2^3 + 1$에서 상수 $+1$을 빠뜨렸습니다.",
                    "weak_concept_id": "mid_algebra",
                },
            },
        },
    },
    "high_vector": {
        "id": "high_vector",
        "stage": "고등 수학",
        "title": "4. 벡터와 평면운동",
        "category": "기하",
        "prerequisites": ["mid_pythagoras", "mid_trig_basic"],
        "lab_type": "vector2d",
        "summary": "크기와 방향을 동시에 가지는 벡터의 연산, 내적, 정사영을 익힙니다.",
        "concept_md": r"""
스칼라가 크기만 갖는 양이라면, **벡터(Vector)**는 **크기와 방향**을 함께 갖는 양입니다. 평면벡터 $\vec{a} = (a_1, a_2)$와 $\vec{b} = (b_1, b_2)$에 대해:

- **크기**: $|\vec{a}| = \sqrt{a_1^2 + a_2^2}$
- **내적 (Dot Product)**: 두 벡터가 이루는 각이 $\theta$일 때,
  $$\vec{a} \cdot \vec{b} = |\vec{a}||\vec{b}|\cos\theta = a_1 b_1 + a_2 b_2$$
- **직교 판별**: 영벡터가 아닌 두 벡터가 수직 $\iff \vec{a} \cdot \vec{b} = 0$.
""",
        "key_formulas": [
            r"\vec{a} \cdot \vec{b} = a_1 b_1 + a_2 b_2 = |\vec{a}||\vec{b}|\cos\theta",
            r"\vec{a} \perp \vec{b} \iff \vec{a} \cdot \vec{b} = 0",
        ],
        "example": {
            "problem": r"두 벡터 $\vec{a} = (3, 4)$, $\vec{b} = (1, -2)$의 내적과 $|\vec{a}|$를 구하시오.",
            "steps": [
                r"1. 크기: $|\vec{a}| = \sqrt{3^2 + 4^2} = 5$",
                r"2. 내적: $\vec{a} \cdot \vec{b} = 3(1) + 4(-2) = 3 - 8 = -5$",
            ],
            "answer": r"$|\vec{a}| = 5,\ \vec{a} \cdot \vec{b} = -5$",
        },
        "practice": [
            {
                "id": "high_vector_p1",
                "difficulty": "응용",
                "question": r"두 벡터 $\vec{a} = (2, k)$와 $\vec{b} = (6, -3)$이 서로 수직일 때, 실수 $k$의 값은?",
                "options": [r"$4$", r"$-4$", r"$1$", r"$-1$"],
                "answer_index": 0,
                "explanation": r"수직 조건은 내적이 $0$이므로 $2(6) + k(-3) = 0 \implies 12 - 3k = 0 \implies k = 4$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$12 - 3k = 0$의 이항 부호를 반대로 계산했습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                    2: {
                        "reason": r"평행 조건($\frac{k}{2} = \frac{-3}{6}$)과 수직 조건을 혼동했습니다.",
                        "weak_concept_id": "high_vector",
                    },
                    3: {
                        "reason": r"평행 조건에서 부호를 반대로 잡았습니다.",
                        "weak_concept_id": "high_vector",
                    },
                },
            },
            {
                "id": "high_vector_p2",
                "difficulty": "응용",
                "question": r"$|\vec{a}| = 2, |\vec{b}| = 3$이고 두 벡터가 이루는 각이 $60^\circ$일 때, $|\vec{a} + \vec{b}|$의 값은?",
                "options": [r"$\sqrt{19}$", r"$\sqrt{13}$", r"$5$", r"$\sqrt{7}$"],
                "answer_index": 0,
                "explanation": r"$|\vec{a}+\vec{b}|^2 = |\vec{a}|^2 + 2\vec{a}\cdot\vec{b} + |\vec{b}|^2 = 4 + 2(2\cdot 3\cdot\cos 60^\circ) + 9 = 4 + 6 + 9 = 19$이므로 $\sqrt{19}$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"내적 항 $2\vec{a}\cdot\vec{b}$를 빼먹고 피타고라스 정리처럼 $4+9=13$만 계산했습니다.",
                        "weak_concept_id": "high_vector",
                    },
                    2: {
                        "reason": r"같은 방향일 때의 크기($2+3=5$)로 계산했습니다.",
                        "weak_concept_id": "high_vector",
                    },
                    3: {
                        "reason": r"덧셈이 아니라 $|\vec{a} - \vec{b}|$를 계산($4 - 6 + 9 = 7$)했습니다.",
                        "weak_concept_id": "high_vector",
                    },
                },
            },
        ],
        "challenge": {
            "title": "코시-슈바르츠 부등식의 벡터적 증명",
            "proof_steps": [
                r"임의의 두 벡터 $\vec{a}, \vec{b}$에 대해 $|\cos\theta| \le 1$입니다.",
                r"따라서 $|\vec{a}\cdot\vec{b}| = |\vec{a}||\vec{b}||\cos\theta| \le |\vec{a}||\vec{b}|$가 성립합니다.",
                r"성분으로 쓰면 $(a_1 b_1 + a_2 b_2)^2 \le (a_1^2 + a_2^2)(b_1^2 + b_2^2)$입니다.",
            ],
            "question": r"실수 $x, y$가 $x^2 + y^2 = 10$을 만족할 때, $3x + y$의 최댓값은?",
            "options": [r"$10$", r"$4\sqrt{10}$", r"$100$", r"$\sqrt{10}$"],
            "answer_index": 0,
            "explanation": r"$\vec{u}=(3, 1), \vec{v}=(x, y)$로 두면 $|\vec{u}\cdot\vec{v}| \le |\vec{u}||\vec{v}| = \sqrt{3^2+1^2}\sqrt{10} = \sqrt{10}\cdot\sqrt{10} = 10$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$|\vec{u}| = \sqrt{3^2+1^2} = \sqrt{10}$인데 $3+1=4$로 계산했습니다.",
                    "weak_concept_id": "mid_pythagoras",
                },
                2: {
                    "reason": r"$(3x+y)^2 \le 100$에서 제곱근을 취하지 않았습니다.",
                    "weak_concept_id": "high_vector",
                },
                3: {
                    "reason": r"두 벡터 크기 중 하나만 반영했습니다.",
                    "weak_concept_id": "high_vector",
                },
            },
        },
    },
    "high_prob": {
        "id": "high_prob",
        "stage": "고등 수학",
        "title": "5. 확률분포와 통계적 추정",
        "category": "확률과 통계",
        "prerequisites": ["mid_prob_stat", "high_integral"],
        "lab_type": "normal_dist",
        "summary": "확률변수, 기댓값, 이항분포, 정규분포의 표준화와 표본평균 분포를 학습합니다.",
        "concept_md": r"""
확률변수가 연속적인 값을 가질 때 확률은 **확률밀도함수 $f(x)$의 적분**으로 주어집니다.

- **연속확률변수**: $P(a \le X \le b) = \int_a^b f(x)\,dx$, 전체 적분값은 $1$입니다.
- **정규분포 $N(m, \sigma^2)$의 표준화**:
  $$Z = \frac{X - m}{\sigma} \sim N(0, 1)$$
- **모평균 추정 (표본 크기 $n$)**: 표본평균 $\bar{X}$는 $N\!\left(m, \frac{\sigma^2}{n}\right)$을 따릅니다.
""",
        "key_formulas": [
            r"E(aX + b) = aE(X) + b, \quad V(aX + b) = a^2 V(X)",
            r"Z = \frac{X - m}{\sigma}",
        ],
        "example": {
            "problem": r"확률변수 $X \sim N(50, 4^2)$일 때, $X = 58$에 대응하는 표준정규분포 확률변수 $Z$의 값을 구하시오.",
            "steps": [
                r"1. 평균 $m = 50$, 표준편차 $\sigma = 4$입니다.",
                r"2. 표준화 공식에 대입하면 $Z = \frac{58 - 50}{4} = \frac{8}{4} = 2$입니다.",
            ],
            "answer": r"$Z = 2$",
        },
        "practice": [
            {
                "id": "high_prob_p1",
                "difficulty": "응용",
                "question": r"이항분포 $B(100, \frac{1}{5})$을 따르는 확률변수 $X$의 평균 $E(X)$와 분산 $V(X)$는?",
                "options": [
                    r"$E(X)=20,\ V(X)=16$",
                    r"$E(X)=20,\ V(X)=4$",
                    r"$E(X)=80,\ V(X)=16$",
                    r"$E(X)=25,\ V(X)=16$",
                ],
                "answer_index": 0,
                "explanation": r"$E(X) = np = 100 \cdot \frac{1}{5} = 20$, $V(X) = np(1-p) = 20 \cdot \frac{4}{5} = 16$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$4$는 분산이 아니라 표준편차 $\sigma(X) = \sqrt{16}$입니다.",
                        "weak_concept_id": "mid_prob_stat",
                    },
                    2: {
                        "reason": r"성공 확률 $p=\frac{1}{5}$ 대신 실패 확률 $1-p=\frac{4}{5}$를 곱해 평균을 구했습니다.",
                        "weak_concept_id": "high_prob",
                    },
                    3: {
                        "reason": r"$100 \div 5 = 20$을 $25$로 잘못 계산했습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                },
            },
            {
                "id": "high_prob_p2",
                "difficulty": "응용",
                "question": r"확률변수 $X$에 대해 $V(X) = 3$일 때, $V(2X - 5)$의 값은?",
                "options": [r"$12$", r"$6$", r"$7$", r"$1$"],
                "answer_index": 0,
                "explanation": r"분산은 평행이동($-5$)에 영향받지 않고 상수배의 제곱에 비례하므로 $V(2X-5) = 2^2 V(X) = 4 \times 3 = 12$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"상수배 $2$를 제곱하지 않고 그대로 곱했습니다.",
                        "weak_concept_id": "mid_prob_stat",
                    },
                    2: {
                        "reason": r"$-5$의 영향이나 제곱 처리를 혼동했습니다.",
                        "weak_concept_id": "high_prob",
                    },
                    3: {
                        "reason": r"기댓값 공식 $2E(X)-5$처럼 상수 $-5$를 그대로 뺐습니다.",
                        "weak_concept_id": "high_prob",
                    },
                },
            },
        ],
        "challenge": {
            "title": "표본평균의 분산이 $\\sigma^2 / n$이 되는 이유",
            "proof_steps": [
                r"독립적으로 추출한 표본 $X_1, \dots, X_n$은 모두 분산 $\sigma^2$을 가집니다.",
                r"$\bar{X} = \frac{1}{n}(X_1 + \dots + X_n)$이므로 독립성으로 인해 $V(\bar{X}) = \frac{1}{n^2}\sum_{i=1}^n V(X_i) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n}$입니다.",
            ],
            "question": r"모표준편차가 $12$인 모집단에서 크기가 $16$인 표본을 임의추출할 때, 표본평균 $\bar{X}$의 표준편차는?",
            "options": [r"$3$", r"$9$", r"$\frac{3}{4}$", r"$48$"],
            "answer_index": 0,
            "explanation": r"$\sigma(\bar{X}) = \frac{\sigma}{\sqrt{n}} = \frac{12}{\sqrt{16}} = \frac{12}{4} = 3$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$9$는 표본평균의 분산 $\frac{144}{16} = 9$입니다.",
                    "weak_concept_id": "high_prob",
                },
                2: {
                    "reason": r"$\sqrt{n}$ 대신 $n=16$으로 직접 나누었습니다.",
                    "weak_concept_id": "high_prob",
                },
                3: {
                    "reason": r"나누는 대신 $\sqrt{n}$을 곱했습니다.",
                    "weak_concept_id": "high_prob",
                },
            },
        },
    },

    # =========================================================================
    # Stage 3: 대학 기초 수학
    # =========================================================================
    "uni_multivar": {
        "id": "uni_multivar",
        "stage": "대학 기초 수학",
        "title": "1. 다변수 미적분학",
        "category": "대학미적분학",
        "prerequisites": ["high_derivative", "high_integral", "high_vector"],
        "lab_type": "multivar",
        "summary": "편미분, 그래디언트(기울기 벡터), 방향도함수, 중적분을 다룹니다.",
        "concept_md": r"""
현실 세계의 함수는 여러 입력 변수 $f(x, y)$에 의존합니다. 다른 변수를 상수로 고정하고 한 변수에 대해서만 미분하는 것을 **편미분(Partial Derivative)**이라고 합니다.

- **그래디언트(Gradient)**: $\nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}\right)$
  그래디언트 벡터는 함수가 **가장 가파르게 증가하는 방향**을 가리키며, 경사하강법(Gradient Descent)의 핵심입니다!
- **전미분**: $df = \frac{\partial f}{\partial x}dx + \frac{\partial f}{\partial y}dy$
""",
        "key_formulas": [
            r"\nabla f(x, y) = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}\right)",
            r"D_{\vec{u}} f = \nabla f \cdot \vec{u} \quad (|\vec{u}| = 1)",
        ],
        "example": {
            "problem": r"$f(x, y) = x^2 y + 3y^2$일 때, 점 $(1, 2)$에서의 그래디언트 $\nabla f(1, 2)$를 구하시오.",
            "steps": [
                r"1. $x$에 대한 편미분 ($y$는 상수 취급): $\frac{\partial f}{\partial x} = 2xy$",
                r"2. $y$에 대한 편미분 ($x$는 상수 취급): $\frac{\partial f}{\partial y} = x^2 + 6y$",
                r"3. $(1, 2)$를 대입하면 $\nabla f(1, 2) = (2(1)(2),\ 1^2 + 6(2)) = (4, 13)$입니다.",
            ],
            "answer": r"$(4, 13)$",
        },
        "practice": [
            {
                "id": "uni_multivar_p1",
                "difficulty": "응용",
                "question": r"$f(x, y) = x^3 - 3xy + y^2$일 때, $\nabla f(2, 1)$은?",
                "options": [r"$(9, -4)$", r"$(12, -4)$", r"$(9, 2)$", r"$(6, -4)$"],
                "answer_index": 0,
                "explanation": r"$f_x = 3x^2 - 3y \implies f_x(2,1) = 12 - 3 = 9$, $f_y = -3x + 2y \implies f_y(2,1) = -6 + 2 = -4$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$f_x$ 계산 시 $-3xy$의 $x$에 대한 편미분 항 $-3y$를 누락했습니다.",
                        "weak_concept_id": "uni_multivar",
                    },
                    2: {
                        "reason": r"$f_y$ 계산 시 $-3xy$를 상수로 잘못 취급해 $-3x$ 항을 빠뜨렸습니다.",
                        "weak_concept_id": "uni_multivar",
                    },
                    3: {
                        "reason": r"$3x^2$에 $x=2$를 대입할 때 $3\times 4 = 12$가 아니라 $9$로 계산했습니다.",
                        "weak_concept_id": "high_derivative",
                    },
                },
            },
            {
                "id": "uni_multivar_p2",
                "difficulty": "응용",
                "question": r"이중적분 $\int_0^1 \int_0^2 (x + y)\,dy\,dx$의 값은?",
                "options": [r"$3$", r"$2$", r"$4$", r"$\frac{3}{2}$"],
                "answer_index": 0,
                "explanation": r"안쪽 적분 $\int_0^2 (x+y)\,dy = \left[xy + \frac{y^2}{2}\right]_0^2 = 2x + 2$이고, 바깥쪽 적분 $\int_0^1 (2x+2)\,dx = [x^2+2x]_0^1 = 3$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"안쪽 적분에서 상수 $x$를 $y$에 대해 적분할 때 $xy$ 대신 $x$로 두었습니다.",
                        "weak_concept_id": "high_integral",
                    },
                    2: {
                        "reason": r"적분 구간 $[0, 1]$과 $[0, 2]$를 혼동했습니다.",
                        "weak_concept_id": "high_integral",
                    },
                    3: {
                        "reason": r"$y$ 적분 상한 $2$ 대신 $1$을 대입했습니다.",
                        "weak_concept_id": "high_integral",
                    },
                },
            },
        ],
        "challenge": {
            "title": "최대 증가 방향과 그래디언트",
            "proof_steps": [
                r"단위벡터 $\vec{u}$ 방향의 방향도함수는 $D_{\vec{u}}f = \nabla f \cdot \vec{u} = |\nabla f||\vec{u}|\cos\theta = |\nabla f|\cos\theta$입니다.",
                r"$\cos\theta$의 최댓값은 $\theta = 0$일 때 $1$이므로, $\vec{u}$가 $\nabla f$와 같은 방향일 때 증가율이 최대($|\nabla f|$)가 됩니다.",
            ],
            "question": r"$f(x, y) = x^2 + 2y^2$의 점 $(1, 1)$에서의 최대 변화율(방향도함수의 최댓값)은?",
            "options": [r"$2\sqrt{5}$", r"$6$", r"$\sqrt{20} / 2$", r"$4$"],
            "answer_index": 0,
            "explanation": r"$\nabla f = (2x, 4y)$이므로 $\nabla f(1,1) = (2, 4)$입니다. 최대 변화율은 $|\nabla f(1,1)| = \sqrt{2^2 + 4^2} = \sqrt{20} = 2\sqrt{5}$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"그래디언트 성분을 유클리드 크기가 아니라 단순 합($2+4$)으로 계산했습니다.",
                    "weak_concept_id": "high_vector",
                },
                2: {
                    "reason": r"$\sqrt{20} = 2\sqrt{5}$인데 불필요하게 $2$로 나누었습니다.",
                    "weak_concept_id": "mid_pythagoras",
                },
                3: {
                    "reason": r"가장 큰 성분 $4$만 택했습니다.",
                    "weak_concept_id": "high_vector",
                },
            },
        },
    },
    "uni_linear_alg": {
        "id": "uni_linear_alg",
        "stage": "대학 기초 수학",
        "title": "2. 행렬과 선형변환",
        "category": "선형대수학",
        "prerequisites": ["high_vector"],
        "lab_type": "matrix2d",
        "summary": "행렬 곱을 공간의 선형변환(회전·확대·전단)으로 이해하고 행렬식과 역행렬을 다룹니다.",
        "concept_md": r"""
행렬 $A$는 단순한 숫자 표가 아니라, 벡터를 다른 벡터로 보내는 **선형변환(Linear Transformation)** $T(\vec{x}) = A\vec{x}$입니다.

- **$2 \times 2$ 행렬과 기저벡터**: 행렬 $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$의 첫 번째 열 $(a, c)^T$는 표준기저 $\hat{i}=(1,0)^T$가 이동한 위치, 두 번째 열 $(b, d)^T$는 $\hat{j}=(0,1)^T$가 이동한 위치입니다.
- **행렬식(Determinant)**: $\det(A) = ad - bc$. 기하학적으로 단위정사각형 넓이의 **부호 있는 배율**입니다. $\det(A) = 0$이면 공간이 찌그러져 역변환이 존재하지 않습니다!
""",
        "key_formulas": [
            r"\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc",
            r"A^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix} \quad (ad - bc \neq 0)",
        ],
        "example": {
            "problem": r"행렬 $A = \begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}$의 행렬식과 역행렬을 구하시오.",
            "steps": [
                r"1. 행렬식: $\det(A) = 2\cdot 3 - 1\cdot 1 = 5 \neq 0$ (가역행렬)",
                r"2. 역행렬 공식 적용: $A^{-1} = \frac{1}{5}\begin{pmatrix} 3 & -1 \\ -1 & 2 \end{pmatrix}$",
            ],
            "answer": r"$\det(A) = 5,\ A^{-1} = \frac{1}{5}\begin{pmatrix} 3 & -1 \\ -1 & 2 \end{pmatrix}$",
        },
        "practice": [
            {
                "id": "uni_linear_alg_p1",
                "difficulty": "응용",
                "question": r"행렬 $A = \begin{pmatrix} 3 & k \\ 2 & 4 \end{pmatrix}$가 역행렬을 갖지 않도록 하는 실수 $k$의 값은?",
                "options": [r"$6$", r"$-6$", r"$\frac{8}{3}$", r"$0$"],
                "answer_index": 0,
                "explanation": r"역행렬이 없으려면 $\det(A) = 0$이어야 하므로 $3 \cdot 4 - 2k = 0 \implies k = 6$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$ad - bc = 0$인데 $ad + bc = 0$으로 부호를 반대로 계산했습니다.",
                        "weak_concept_id": "uni_linear_alg",
                    },
                    2: {
                        "reason": r"대각 원소 곱과 반대각 원소 곱을 잘못 짝지었습니다.",
                        "weak_concept_id": "uni_linear_alg",
                    },
                    3: {
                        "reason": r"$k=0$이면 $\det(A)=12 \neq 0$이므로 역행렬이 존재합니다.",
                        "weak_concept_id": "uni_linear_alg",
                    },
                },
            },
            {
                "id": "uni_linear_alg_p2",
                "difficulty": "응용",
                "question": r"선형변환 $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$는 점 $(2, 3)$을 어느 점으로 이동시키는가?",
                "options": [r"$(-3, 2)$", r"$(3, -2)$", r"$(-2, 3)$", r"$(2, -3)$"],
                "answer_index": 0,
                "explanation": r"$\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 2 \\ 3 \end{pmatrix} = \begin{pmatrix} -3 \\ 2 \end{pmatrix}$ (반시계 방향 $90^\circ$ 회전)입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"반시계 $90^\circ$가 아니라 시계 방향 $90^\circ$ 회전으로 계산했습니다.",
                        "weak_concept_id": "uni_linear_alg",
                    },
                    2: {
                        "reason": r"행렬 곱셈 시 행과 열의 내적 순서를 착각했습니다.",
                        "weak_concept_id": "high_vector",
                    },
                    3: {
                        "reason": r"$x$축 대칭 변환 $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$과 혼동했습니다.",
                        "weak_concept_id": "uni_linear_alg",
                    },
                },
            },
        ],
        "challenge": {
            "title": "행렬 곱의 행렬식 보존: $\\det(AB) = \\det(A)\\det(B)$",
            "proof_steps": [
                r"선형변환 $B$는 모든 도형의 넓이를 $|\det(B)|$배로 스케일링합니다.",
                r"이어서 선형변환 $A$를 적용하면 넓이가 추가로 $|\det(A)|$배 되므로 합성변환 $AB$의 넓이 배율은 $|\det(A)\det(B)|$가 됩니다.",
            ],
            "question": r"$\det(A) = 3, \det(B) = -2$인 $2 \times 2$ 행렬에 대해 $\det(2 A B^{-1})$의 값은?",
            "options": [r"$-6$", r"$-3$", r"$-\frac{3}{2}$", r"$-12$"],
            "answer_index": 0,
            "explanation": r"$2 \times 2$ 행렬의 스칼라배는 $\det(2M) = 2^2 \det(M) = 4\det(M)$입니다. 따라서 $4 \cdot \det(A) \cdot \frac{1}{\det(B)} = 4 \cdot 3 \cdot \left(-\frac{1}{2}\right) = -6$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$\det(2M) = 2^n \det(M)$ ($n=2$이므로 $4$배)인데 $2$배만 곱했습니다.",
                    "weak_concept_id": "uni_linear_alg",
                },
                2: {
                    "reason": r"스칼라배 $2$를 행렬식 밖으로 꺼내지 않았습니다.",
                    "weak_concept_id": "uni_linear_alg",
                },
                3: {
                    "reason": r"$\det(B^{-1}) = \frac{1}{\det(B)}$인데 $\det(B)$를 그대로 곱하고 $2$배만 했습니다.",
                    "weak_concept_id": "uni_linear_alg",
                },
            },
        },
    },
    "uni_eigen": {
        "id": "uni_eigen",
        "stage": "대학 기초 수학",
        "title": "3. 고유값과 고유벡터",
        "category": "선형대수학",
        "prerequisites": ["uni_linear_alg"],
        "lab_type": "eigen",
        "summary": "선형변환을 적용해도 방향이 변하지 않는 고유벡터와 크기 배율인 고유값을 구합니다.",
        "concept_md": r"""
선형변환 $A$를 가했을 때 방향은 바뀌지 않고 크기만 $\lambda$배 되는 영벡터가 아닌 벡터 $\vec{v}$를 **고유벡터(Eigenvector)**, 그때의 배율 $\lambda$를 **고유값(Eigenvalue)**이라 합니다.

$$A\vec{v} = \lambda \vec{v} \iff (A - \lambda I)\vec{v} = \vec{0}$$

자명하지 않은 해($\vec{v} \neq \vec{0}$)가 존재하려면 행렬식이 $0$이어야 합니다(**특성방정식**):
$$\det(A - \lambda I) = 0$$
""",
        "key_formulas": [
            r"A\vec{v} = \lambda \vec{v}",
            r"\det(A - \lambda I) = \lambda^2 - \operatorname{tr}(A)\lambda + \det(A) = 0",
        ],
        "example": {
            "problem": r"행렬 $A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$의 고유값을 구하시오.",
            "steps": [
                r"1. 특성방정식: $\det\begin{pmatrix} 4-\lambda & 1 \\ 2 & 3-\lambda \end{pmatrix} = (4-\lambda)(3-\lambda) - 2 = 0$",
                r"2. 전개하면 $\lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2) = 0$",
                r"3. 따라서 고유값은 $\lambda = 5, 2$입니다.",
            ],
            "answer": r"$\lambda = 5,\ 2$",
        },
        "practice": [
            {
                "id": "uni_eigen_p1",
                "difficulty": "응용",
                "question": r"행렬 $A = \begin{pmatrix} 3 & 0 \\ 0 & -2 \end{pmatrix}$의 모든 고유값의 곱과 합은?",
                "options": [
                    r"합 $1$, 곱 $-6$",
                    r"합 $-1$, 곱 $-6$",
                    r"합 $1$, 곱 $6$",
                    r"합 $5$, 곱 $6$",
                ],
                "answer_index": 0,
                "explanation": r"대각행렬의 고유값은 대각원소 그 자체인 $3$과 $-2$입니다. 합(대각합)은 $1$, 곱(행렬식)은 $-6$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$3 + (-2) = 1$의 부호를 반대로 계산했습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                    2: {
                        "reason": r"$-2$의 음수 부호를 곱셈에서 빠뜨렸습니다.",
                        "weak_concept_id": "uni_linear_alg",
                    },
                    3: {
                        "reason": r"절댓값으로 합과 곱을 계산했습니다.",
                        "weak_concept_id": "uni_eigen",
                    },
                },
            },
            {
                "id": "uni_eigen_p2",
                "difficulty": "응용",
                "question": r"행렬 $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$의 고유값 $\lambda = 3$에 대응하는 고유벡터 중 하나는?",
                "options": [
                    r"$(1, 1)^T$",
                    r"$(1, -1)^T$",
                    r"$(2, 1)^T$",
                    r"$(1, 0)^T$",
                ],
                "answer_index": 0,
                "explanation": r"$(A - 3I)\vec{v} = \begin{pmatrix} -1 & 1 \\ 1 & -1 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \vec{0} \implies x = y$이므로 $(1, 1)^T$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$(1, -1)^T$는 $\lambda = 3$이 아니라 $\lambda = 1$에 대응하는 고유벡터입니다.",
                        "weak_concept_id": "uni_eigen",
                    },
                    2: {
                        "reason": r"$A\begin{pmatrix} 2 \\ 1 \end{pmatrix} = \begin{pmatrix} 5 \\ 4 \end{pmatrix}$로 스칼라배가 아닙니다.",
                        "weak_concept_id": "uni_linear_alg",
                    },
                    3: {
                        "reason": r"행렬의 첫 번째 열 벡터와 혼동했습니다.",
                        "weak_concept_id": "uni_linear_alg",
                    },
                },
            },
        ],
        "challenge": {
            "title": "대각화와 거듭제곱 $A^k = P D^k P^{-1}$",
            "proof_steps": [
                r"선형독립인 고유벡터들을 열로 모은 행렬을 $P$, 고유값을 대각에 배치한 행렬을 $D$라 하면 $AP = PD \implies A = PDP^{-1}$입니다.",
                r"그러면 $A^k = (PDP^{-1})(PDP^{-1})\cdots(PDP^{-1}) = P D^k P^{-1}$로 간단히 계산됩니다.",
            ],
            "question": r"고유값이 $\lambda_1 = 2, \lambda_2 = -1$인 대각화 가능 행렬 $A$에 대해 $A^3$의 고유값의 합(대각합)은?",
            "options": [r"$7$", r"$9$", r"$1$", r"$-7$"],
            "answer_index": 0,
            "explanation": r"$A$의 고유값이 $\lambda$이면 $A^3$의 고유값은 $\lambda^3$입니다. 따라서 $2^3 + (-1)^3 = 8 - 1 = 7$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$(-1)^3 = -1$인데 $+1$로 계산해 $8+1=9$가 되었습니다.",
                    "weak_concept_id": "mid_algebra",
                },
                2: {
                    "reason": r"세제곱하지 않고 $A$의 대각합 $2 + (-1) = 1$을 구했습니다.",
                    "weak_concept_id": "uni_eigen",
                },
                3: {
                    "reason": r"부호를 반대로 적용했습니다.",
                    "weak_concept_id": "uni_eigen",
                },
            },
        },
    },
    "uni_ode": {
        "id": "uni_ode",
        "stage": "대학 기초 수학",
        "title": "4. 상미분방정식(ODE)",
        "category": "공업수학",
        "prerequisites": ["high_derivative", "high_integral"],
        "lab_type": "ode",
        "summary": "변화율과 상태량 사이의 방정식을 세우고 변수분리형 및 2계 선형 ODE를 풉니다.",
        "concept_md": r"""
자연 현상의 법칙(뉴턴의 운동 법칙, 방사성 붕괴, 회로 이론)은 대부분 미지 함수와 그 도함수 사이의 관계식인 **미분방정식**으로 기술됩니다.

- **변수분리형 1계 ODE**: $\frac{dy}{dx} = g(x)h(y) \implies \int \frac{1}{h(y)}\,dy = \int g(x)\,dx$
- **지수 성장/감쇠 모델**: $\frac{dy}{dt} = k y \implies y(t) = y_0 e^{kt}$
- **2계 상수계수 선형 ODE**: $y'' + ay' + by = 0$은 특성방정식 $r^2 + ar + b = 0$의 근으로 일반해를 구합니다.
""",
        "key_formulas": [
            r"\frac{dy}{dt} = ky \implies y(t) = C e^{kt}",
            r"y'' + ay' + by = 0 \implies r^2 + ar + b = 0",
        ],
        "example": {
            "problem": r"초기값 문제 $\frac{dy}{dt} = -2y,\ y(0) = 5$의 해를 구하시오.",
            "steps": [
                r"1. 변수분리: $\frac{1}{y}\,dy = -2\,dt$",
                r"2. 양변 적분: $\ln|y| = -2t + C_1 \implies y(t) = Ce^{-2t}$",
                r"3. 초기조건 $y(0) = 5$ 대입: $C = 5$, 따라서 $y(t) = 5e^{-2t}$",
            ],
            "answer": r"$y(t) = 5e^{-2t}$",
        },
        "practice": [
            {
                "id": "uni_ode_p1",
                "difficulty": "응용",
                "question": r"미분방정식 $y'' - 5y' + 6y = 0$의 일반해는?",
                "options": [
                    r"$y = C_1 e^{2x} + C_2 e^{3x}$",
                    r"$y = C_1 e^{-2x} + C_2 e^{-3x}$",
                    r"$y = C_1 e^{5x} + C_2 e^{6x}$",
                    r"$y = (C_1 + C_2 x)e^{2x}$",
                ],
                "answer_index": 0,
                "explanation": r"특성방정식 $r^2 - 5r + 6 = (r-2)(r-3) = 0$의 근이 $r = 2, 3$이므로 $y = C_1 e^{2x} + C_2 e^{3x}$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$(r-2)(r-3)=0$의 근의 부호를 반대로 잡았습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                    2: {
                        "reason": r"계수 $-5, 6$을 그대로 지수에 넣었습니다. 특성방정식의 근을 구해야 합니다.",
                        "weak_concept_id": "uni_ode",
                    },
                    3: {
                        "reason": r"중근일 때 쓰는 해의 꼴입니다. 서로 다른 두 실근이 나오면 $e^{r_1 x}$과 $e^{r_2 x}$의 선형결합입니다.",
                        "weak_concept_id": "uni_ode",
                    },
                },
            },
            {
                "id": "uni_ode_p2",
                "difficulty": "응용",
                "question": r"변수분리형 ODE $\frac{dy}{dx} = \frac{x}{y}$ ($y > 0$), $y(0) = 2$의 해는?",
                "options": [
                    r"$y = \sqrt{x^2 + 4}$",
                    r"$y = \sqrt{x^2 + 2}$",
                    r"$y = x^2 + 2$",
                    r"$y = 2e^{x^2/2}$",
                ],
                "answer_index": 0,
                "explanation": r"$y\,dy = x\,dx$를 적분하면 $\frac{1}{2}y^2 = \frac{1}{2}x^2 + C \implies y^2 = x^2 + C'$. $y(0)=2$이므로 $C'=4$, $y = \sqrt{x^2 + 4}$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$y(0)=2$를 대입할 때 $y^2$이 아니라 $y$ 자리에 $2$를 넣어 $C'=2$로 잘못 구했습니다.",
                        "weak_concept_id": "uni_ode",
                    },
                    2: {
                        "reason": r"좌변의 $y$를 적분할 때 $\frac{1}{2}y^2$ 대신 $y$로 두었습니다.",
                        "weak_concept_id": "high_integral",
                    },
                    3: {
                        "reason": r"$\frac{dy}{dx} = xy$ 꼴의 해와 혼동했습니다.",
                        "weak_concept_id": "uni_ode",
                    },
                },
            },
        ],
        "challenge": {
            "title": "오일러 공식과 감쇠 없는 조화진동자 $y'' + \\omega^2 y = 0$",
            "proof_steps": [
                r"특성방정식 $r^2 + \omega^2 = 0$의 근은 순허수 $r = \pm i\omega$입니다.",
                r"오일러 공식 $e^{\pm i\omega t} = \cos(\omega t) \pm i\sin(\omega t)$를 선형결합해 실수해를 얻습니다:",
                r"$y(t) = A\cos(\omega t) + B\sin(\omega t)$",
            ],
            "question": r"$y'' + 9y = 0$이고 $y(0) = 2, y'(0) = 6$일 때, $y(t)$는?",
            "options": [
                r"$2\cos(3t) + 2\sin(3t)$",
                r"$2\cos(3t) + 6\sin(3t)$",
                r"$2\cos(9t) + \frac{2}{3}\sin(9t)$",
                r"$2e^{3t} + 2e^{-3t}$",
            ],
            "answer_index": 0,
            "explanation": r"$\omega = 3$이므로 $y(t) = A\cos(3t) + B\sin(3t)$. $y(0)=A=2$, $y'(t)=-3A\sin(3t)+3B\cos(3t)$에서 $y'(0)=3B=6 \implies B=2$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$\sin(3t)$를 미분할 때 연쇄법칙의 계수 $3$이 나오는 것을 놓쳐 $B = 6$으로 두었습니다.",
                    "weak_concept_id": "high_derivative",
                },
                2: {
                    "reason": r"$\omega^2 = 9$에서 $\omega = 3$인데 $\omega = 9$로 대입했습니다.",
                    "weak_concept_id": "uni_ode",
                },
                3: {
                    "reason": r"$r^2 - 9 = 0$과 $r^2 + 9 = 0$을 혼동했습니다.",
                    "weak_concept_id": "uni_ode",
                },
            },
        },
    },

    # =========================================================================
    # Stage 4: 심화 대학 수학
    # =========================================================================
    "adv_pde": {
        "id": "adv_pde",
        "stage": "심화 대학 수학",
        "title": "1. 편미분방정식",
        "category": "미분방정식",
        "prerequisites": ["uni_multivar", "uni_ode"],
        "lab_type": "pde_heat",
        "summary": "열방정식·파동방정식·라플라스 방정식의 물리적 의미와 변수분리법을 학습합니다.",
        "concept_md": r"""
시간과 공간 등 **두 개 이상의 독립변수**에 대한 편도함수를 포함하는 방정식을 **편미분방정식(PDE)**이라고 합니다.

- **열(확산) 방정식** (포물형): $\frac{\partial u}{\partial t} = \alpha \frac{\partial^2 u}{\partial x^2}$
- **파동 방정식** (쌍곡형): $\frac{\partial^2 u}{\partial t^2} = c^2 \frac{\partial^2 u}{\partial x^2}$
- **라플라스 방정식** (타원형): $\nabla^2 u = \frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} = 0$

선형 PDE는 주로 **변수분리법** $u(x, t) = X(x)T(t)$와 **푸리에 급수** 중첩으로 해를 구성합니다.
""",
        "key_formulas": [
            r"u_t = \alpha u_{xx} \quad (\text{1차원 열방정식})",
            r"u_{tt} = c^2 u_{xx} \quad (\text{1차원 파동방정식})",
            r"B^2 - 4AC \begin{cases} > 0 & \text{쌍곡형} \\ = 0 & \text{포물형} \\ < 0 & \text{타원형} \end{cases}",
        ],
        "example": {
            "problem": r"열방정식 $u_t = u_{xx}$에 변수분리 $u(x,t) = X(x)T(t)$를 대입해 두 ODE로 분리하시오.",
            "steps": [
                r"1. $X(x)T'(t) = X''(x)T(t)$의 양변을 $X(x)T(t)$로 나눕니다.",
                r"2. $\frac{T'(t)}{T(t)} = \frac{X''(x)}{X(x)} = -\lambda$ (상수)",
                r"3. $T' + \lambda T = 0$, $X'' + \lambda X = 0$ 두 개의 상미분방정식으로 분리됩니다.",
            ],
            "answer": r"$T' + \lambda T = 0,\quad X'' + \lambda X = 0$",
        },
        "practice": [
            {
                "id": "adv_pde_p1",
                "difficulty": "응용",
                "question": r"2계 선형 PDE $u_{xx} + 4u_{yy} = 0$의 유형(분류)은 무엇인가?",
                "options": [
                    r"타원형 (Elliptic)",
                    r"포물형 (Parabolic)",
                    r"쌍곡형 (Hyperbolic)",
                    r"1계 선형 PDE",
                ],
                "answer_index": 0,
                "explanation": r"$A=1, B=0, C=4$이므로 판별식 $B^2 - 4AC = 0 - 16 = -16 < 0$입니다. 따라서 타원형 PDE입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"포물형은 판별식 $B^2 - 4AC = 0$일 때입니다.",
                        "weak_concept_id": "adv_pde",
                    },
                    2: {
                        "reason": r"쌍곡형은 $B^2 - 4AC > 0$ (예: $u_{xx} - 4u_{yy} = 0$)일 때입니다.",
                        "weak_concept_id": "adv_pde",
                    },
                    3: {
                        "reason": r"2계 편도함수 $u_{xx}, u_{yy}$가 포함되어 있으므로 2계 PDE입니다.",
                        "weak_concept_id": "uni_multivar",
                    },
                },
            },
            {
                "id": "adv_pde_p2",
                "difficulty": "응용",
                "question": r"열방정식 $u_t = \alpha u_{xx}$ ($\alpha > 0$)에서 경계조건 $u(0,t)=u(L,t)=0$을 만족하는 해의 시간 감쇠 인자는?",
                "options": [
                    r"$e^{-\alpha (n\pi/L)^2 t}$",
                    r"$\cos\!\left(\frac{n\pi \alpha}{L}t\right)$",
                    r"$e^{+\alpha (n\pi/L)^2 t}$",
                    r"$e^{-t / L}$",
                ],
                "answer_index": 0,
                "explanation": r"$X''+\lambda X=0$과 경계조건에서 $\lambda_n = (n\pi/L)^2$이고, $T' = -\alpha\lambda_n T$에서 $T_n(t) = e^{-\alpha (n\pi/L)^2 t}$가 나옵니다.",
                "misconceptions": {
                    1: {
                        "reason": r"삼각함수 진동 해는 열방정식이 아니라 **파동방정식** $u_{tt} = c^2 u_{xx}$에서 나타납니다.",
                        "weak_concept_id": "adv_pde",
                    },
                    2: {
                        "reason": r"열은 시간이 지나면 균일하게 식어야 하므로 양의 지수는 물리적으로 발산합니다($T' = -\alpha \lambda T$).",
                        "weak_concept_id": "uni_ode",
                    },
                    3: {
                        "reason": r"고유값 $\lambda_n = (n\pi/L)^2$과 확산계수 $\alpha$가 빠졌습니다.",
                        "weak_concept_id": "uni_ode",
                    },
                },
            },
        ],
        "challenge": {
            "title": "달랑베르(d'Alembert) 파동방정식 해",
            "proof_steps": [
                r"$\xi = x - ct, \eta = x + ct$로 변수 변환하면 $u_{tt} - c^2 u_{xx} = -4c^2 u_{\xi\eta} = 0$이 됩니다.",
                r"따라서 일반해는 왼쪽과 오른쪽으로 전파하는 두 파동의 합 $u(x,t) = F(x - ct) + G(x + ct)$입니다.",
            ],
            "question": r"1차원 파동방정식 $u_{tt} = 9 u_{xx}$에서 초기 속도 $u_t(x,0)=0$, 초기 변위 $u(x,0) = f(x)$일 때 해 $u(x, t)$는?",
            "options": [
                r"$\frac{1}{2}[f(x - 3t) + f(x + 3t)]$",
                r"$\frac{1}{2}[f(x - 9t) + f(x + 9t)]$",
                r"$f(x - 3t)$",
                r"$f(x - 3t) + f(x + 3t)$",
            ],
            "answer_index": 0,
            "explanation": r"$c^2 = 9 \implies c = 3$이고 초기 속도가 $0$일 때 달랑베르 공식은 $u(x,t) = \frac{1}{2}[f(x-ct) + f(x+ct)]$입니다.",
            "misconceptions": {
                1: {
                    "reason": r"파동 속도 $c$는 $\sqrt{9} = 3$입니다.",
                    "weak_concept_id": "adv_pde",
                },
                2: {
                    "reason": r"정지 상태에서 출발한 파동은 양쪽 방향으로 절반씩 나뉘어 진행합니다.",
                    "weak_concept_id": "adv_pde",
                },
                3: {
                    "reason": r"$t=0$을 대입하면 $2f(x)$가 되어 초기조건 $u(x,0)=f(x)$에 위배됩니다.",
                    "weak_concept_id": "adv_pde",
                },
            },
        },
    },
    "adv_complex": {
        "id": "adv_complex",
        "stage": "심화 대학 수학",
        "title": "2. 복소해석학",
        "category": "복소함수론",
        "prerequisites": ["uni_multivar", "mid_trig_basic"],
        "lab_type": "complex_plane",
        "summary": "복소평면, 오일러 공식, 코시-리만 방정식(정칙함수), 유수 정리를 탐구합니다.",
        "concept_md": r"""
복소수 $z = x + iy = r(\cos\theta + i\sin\theta) = r e^{i\theta}$ 위에서의 미분가능성(정칙성)은 실함수보다 훨씬 강력한 조건입니다!

- **코시-리만 방정식**: $f(z) = u(x,y) + iv(x,y)$가 정칙(Holomorphic)이면:
  $$\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \qquad \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$$
- **코시 적분 정리 & 유수 정리**: 정칙함수의 닫힌 경로 적분은 $0$이며, 특이점이 내부에 있으면 유수(Residue)의 합에 $2\pi i$를 곱한 값이 됩니다.
""",
        "key_formulas": [
            r"e^{i\theta} = \cos\theta + i\sin\theta",
            r"u_x = v_y, \quad u_y = -v_x",
            r"\oint_C f(z)\,dz = 2\pi i \sum \operatorname{Res}(f, z_k)",
        ],
        "example": {
            "problem": r"복소수 $z = 1 + i$를 극형식 $re^{i\theta}$로 나타내고 $(1+i)^4$을 구하시오.",
            "steps": [
                r"1. 크기 $r = \sqrt{1^2 + 1^2} = \sqrt{2}$, 편각 $\theta = \frac{\pi}{4}$이므로 $z = \sqrt{2}e^{i\pi/4}$.",
                r"2. $(1+i)^4 = (\sqrt{2})^4 e^{i\pi} = 4(-1) = -4$.",
            ],
            "answer": r"$\sqrt{2}e^{i\pi/4},\quad (1+i)^4 = -4$",
        },
        "practice": [
            {
                "id": "adv_complex_p1",
                "difficulty": "응용",
                "question": r"함수 $f(z) = u(x, y) + i v(x, y)$에서 $u(x, y) = x^2 - y^2$일 때, 정칙함수가 되도록 하는 $v(x, y)$ (단, $v(0,0)=0$)는?",
                "options": [
                    r"$2xy$",
                    r"$-2xy$",
                    r"$x^2 + y^2$",
                    r"$2x - 2y$",
                ],
                "answer_index": 0,
                "explanation": r"코시-리만 방정식에 의해 $v_y = u_x = 2x \implies v = 2xy + g(x)$, $v_x = 2y + g'(x) = -u_y = 2y \implies g'(x)=0$. 따라서 $v = 2xy$ ($f(z)=z^2$)입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$u_y = -2y$이므로 $-u_y = +2y$입니다. 부호 처리를 반대로 했습니다.",
                        "weak_concept_id": "adv_complex",
                    },
                    2: {
                        "reason": r"$x^2 + y^2$는 $v_y = 2y \neq u_x = 2x$이므로 코시-리만 방정식을 만족하지 않습니다.",
                        "weak_concept_id": "uni_multivar",
                    },
                    3: {
                        "reason": r"적분 대신 편도함수를 그대로 더했습니다.",
                        "weak_concept_id": "uni_multivar",
                    },
                },
            },
            {
                "id": "adv_complex_p2",
                "difficulty": "응용",
                "question": r"단위원 $|z| = 1$을 양의 방향으로 한 바퀴 도는 적분 $\oint_{|z|=1} \frac{1}{z}\,dz$의 값은?",
                "options": [r"$2\pi i$", r"$0$", r"$\pi i$", r"$1$"],
                "answer_index": 0,
                "explanation": r"$z = e^{i\theta}$ ($0 \le \theta \le 2\pi$)로 매개화하면 $\int_0^{2\pi} \frac{ie^{i\theta}}{e^{i\theta}}d\theta = 2\pi i$입니다 (유수 $\operatorname{Res}(1/z, 0)=1$).",
                "misconceptions": {
                    1: {
                        "reason": r"$1/z$는 원 내부 $z=0$에 단순극(특이점)이 있어 해석적이지 않으므로 코시 정리($0$)가 적용되지 않습니다.",
                        "weak_concept_id": "adv_complex",
                    },
                    2: {
                        "reason": r"단위원 전체 둘레는 $0$에서 $\pi$가 아니라 $2\pi$입니다.",
                        "weak_concept_id": "mid_trig_basic",
                    },
                    3: {
                        "reason": r"$2\pi i$를 곱하지 않고 유수 값만 답했습니다.",
                        "weak_concept_id": "adv_complex",
                    },
                },
            },
        ],
        "challenge": {
            "title": "오일러 항등식 $e^{i\\pi} + 1 = 0$과 코시 적분의 연결",
            "proof_steps": [
                r"지수함수의 매클로린 급수 $e^z = \sum_{n=0}^\infty \frac{z^n}{n!}$에 $z = i\theta$를 대입하면 실수부와 허수부가 각각 $\cos\theta$와 $\sin\theta$의 급수로 분리됩니다.",
                r"따라서 $e^{i\theta} = \cos\theta + i\sin\theta$가 성립하며, $\theta = \pi$를 대입하면 $e^{i\pi} = -1$이 됩니다.",
            ],
            "question": r"$i^i$의 주값(Principal Value, $\operatorname{Arg}(i) = \pi/2$)은?",
            "options": [r"$e^{-\pi/2}$", r"$e^{\pi/2}$", r"$i e^{-\pi/2}$", r"$-1$"],
            "answer_index": 0,
            "explanation": r"$i = e^{i\pi/2}$이므로 $i^i = (e^{i\pi/2})^i = e^{i^2 \pi/2} = e^{-\pi/2}$ (놀랍게도 실수!)입니다.",
            "misconceptions": {
                1: {
                    "reason": r"$i \cdot i = i^2 = -1$인데 $+1$로 계산했습니다.",
                    "weak_concept_id": "adv_complex",
                },
                2: {
                    "reason": r"지수 법칙 적용 후 $i$가 사라집니다.",
                    "weak_concept_id": "adv_complex",
                },
                3: {
                    "reason": r"$\theta = \pi$와 $\theta = \pi/2$ 및 지수 형태를 혼동했습니다.",
                    "weak_concept_id": "adv_complex",
                },
            },
        },
    },
    "adv_abstract_alg": {
        "id": "adv_abstract_alg",
        "stage": "심화 대학 수학",
        "title": "3. 추상대수학(군/환/체)",
        "category": "현대대수학",
        "prerequisites": ["mid_algebra", "uni_linear_alg"],
        "lab_type": "group_zn",
        "summary": "대수적 연산의 본질을 추상화한 군(Group), 환(Ring), 체(Field)의 공리와 구조를 다룹니다.",
        "concept_md": r"""
수, 행렬, 대칭 변환이 공통으로 가지는 **연산의 구조**를 공리로 뽑아낸 것이 추상대수학입니다.

- **군 (Group, $(G, *)$)**: 집합 $G$와 이항연산 $*$이 다음 4가지(닫힘·결합법칙·항등원·역원)를 만족할 때 군이라 합니다.
  예: $(\mathbb{Z}, +)$, $(\mathbb{Z}_n, +_n)$, 가역행렬군 $GL_n(\mathbb{R})$
- **라그랑주 정리**: 유한군 $G$의 부분군 $H$의 위수 $|H|$는 항상 $|G|$를 나눕니다.
- **환(Ring)과 체(Field)**: 덧셈(아벨군)과 곱셈이 분배법칙으로 연결되면 **환**, 여기에 0이 아닌 모든 원소의 곱셈 역원이 존재하고 곱셈이 가환이면 **체**($\mathbb{Q}, \mathbb{R}, \mathbb{C}, \mathbb{Z}_p$)입니다.
""",
        "key_formulas": [
            r"|H| \mid |G| \quad (\text{라그랑주 정리})",
            r"\mathbb{Z}_n \text{이 체(Field)} \iff n \text{은 소수(prime)}",
        ],
        "example": {
            "problem": r"덧셈군 $(\mathbb{Z}_6, +_6)$에서 원소 $\bar{2}$의 위수(order)를 구하시오.",
            "steps": [
                r"1. 항등원은 $\bar{0}$입니다.",
                r"2. $\bar{2}$를 반복해서 더합니다: $\bar{2}$, $\bar{2}+\bar{2}=\bar{4}$, $\bar{2}+\bar{2}+\bar{2}=\bar{6}=\bar{0}$.",
                r"3. 처음으로 항등원 $\bar{0}$이 되는 최소 양의 정수 횟수는 $3$이므로 위수는 $3$입니다.",
            ],
            "answer": r"$3$",
        },
        "practice": [
            {
                "id": "adv_abstract_alg_p1",
                "difficulty": "응용",
                "question": r"다음 잉여류 환 $\mathbb{Z}_n$ 중 곱셈에 대한 0이 아닌 모든 원소가 역원을 가져 **체(Field)**가 되는 것은?",
                "options": [
                    r"$\mathbb{Z}_7$",
                    r"$\mathbb{Z}_4$",
                    r"$\mathbb{Z}_6$",
                    r"$\mathbb{Z}_9$",
                ],
                "answer_index": 0,
                "explanation": r"$\mathbb{Z}_n$이 체가 되려면 영인자(zero divisor)가 없어야 하며 이는 $n$이 소수인 것과 동치입니다. $7$만 소수입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$\mathbb{Z}_4$에서는 $\bar{2}\cdot\bar{2}=\bar{0}$이므로 $\bar{2}$의 곱셈 역원이 없습니다.",
                        "weak_concept_id": "adv_abstract_alg",
                    },
                    2: {
                        "reason": r"$\mathbb{Z}_6$에서는 $\bar{2}\cdot\bar{3}=\bar{0}$인 영인자가 존재합니다.",
                        "weak_concept_id": "adv_abstract_alg",
                    },
                    3: {
                        "reason": r"$9 = 3^2$으로 합성수이므로 $\bar{3}\cdot\bar{3}=\bar{0}$입니다.",
                        "weak_concept_id": "adv_abstract_alg",
                    },
                },
            },
            {
                "id": "adv_abstract_alg_p2",
                "difficulty": "응용",
                "question": r"원소가 $15$개인 유한군 $G$의 부분군 $H$의 위수 $|H|$로 가능한 값들의 집합은?",
                "options": [
                    r"$\{1, 3, 5, 15\}$",
                    r"$\{1, 2, 3, 5, 15\}$",
                    r"$\{3, 5, 15\}$",
                    r"$\{1, 15\}$",
                ],
                "answer_index": 0,
                "explanation": r"라그랑주 정리에 의해 $|H|$는 $|G|=15$의 약수여야 합니다. 따라서 $\{1, 3, 5, 15\}$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$2$는 $15$의 약수가 아니므로 위수가 $2$인 부분군은 존재할 수 없습니다.",
                        "weak_concept_id": "adv_abstract_alg",
                    },
                    2: {
                        "reason": r"항등원만으로 이루어진 자명한 부분군 $\{e\}$의 위수 $1$이 누락되었습니다.",
                        "weak_concept_id": "adv_abstract_alg",
                    },
                    3: {
                        "reason": r"$15$는 합성수($3 \times 5$)이므로 위수 $3, 5$인 부분군도 가집니다.",
                        "weak_concept_id": "adv_abstract_alg",
                    },
                },
            },
        ],
        "challenge": {
            "title": "군에서 항등원과 역원의 유일성 증명",
            "proof_steps": [
                r"만약 두 항등원 $e, e'$이 있다면 항등원의 정의에 의해 $e = e * e' = e'$이므로 항등원은 유일합니다.",
                r"원소 $a$의 역원이 $b, c$ 두 개라면 $b = b * e = b * (a * c) = (b * a) * c = e * c = c$이므로 역원도 유일합니다.",
            ],
            "question": r"유한군 $G$의 위수가 소수 $p$일 때, $G$에 대해 항상 성립하는 것은?",
            "options": [
                r"$G$는 순환군이며 따라서 가환군(아벨군)이다",
                r"$G$는 비가환군(non-abelian)이다",
                r"$G$는 위수 $2$인 부분군을 반드시 갖는다",
                r"$G$의 생성원은 오직 $1$개뿐이다",
            ],
            "answer_index": 0,
            "explanation": r"라그랑주 정리에 의해 항등원이 아닌 원소 $g$가 생성하는 부분군 $\langle g \rangle$의 위수는 $p$의 약수($>1$)이므로 $p = |G|$가 됩니다. 따라서 $G = \langle g \rangle$는 순환군이고 모든 순환군은 아벨군입니다.",
            "misconceptions": {
                1: {
                    "reason": r"소수 위수의 군은 항상 순환군이므로 교환법칙이 성립합니다.",
                    "weak_concept_id": "adv_abstract_alg",
                },
                2: {
                    "reason": r"$p=3, 5, 7$ 등 홀수 소수일 때 $2$는 $p$를 나누지 않습니다.",
                    "weak_concept_id": "adv_abstract_alg",
                },
                3: {
                    "reason": r"항등원을 제외한 모든 $p-1$개의 원소가 생성원이 됩니다.",
                    "weak_concept_id": "adv_abstract_alg",
                },
            },
        },
    },
    "adv_topology": {
        "id": "adv_topology",
        "stage": "심화 대학 수학",
        "title": "4. 위상수학 개론",
        "category": "위상수학",
        "prerequisites": ["high_limit", "adv_abstract_alg"],
        "lab_type": "topology_euler",
        "summary": "거리 개념 없이 열린집합(Open Set)만으로 연속성과 연결성, 콤팩트성, 위상불변량을 정의합니다.",
        "concept_md": r"""
위상수학(Topology)은 도형을 자르거나 붙이지 않고 연속적으로 늘이거나 구부릴 때 변하지 않는 성질(**위상적 성질**)을 연구합니다.

- **위상공간 $(X, \mathcal{T})$**: $X$의 부분집합족 $\mathcal{T}$(열린집합들)가 다음을 만족해야 합니다:
  1. $\emptyset, X \in \mathcal{T}$
  2. 임의 개수의 합집합이 $\mathcal{T}$에 속함
  3. **유한 개**의 교집합이 $\mathcal{T}$에 속함
- **연속함수의 위상적 정의**: $f: X \to Y$가 연속 $\iff$ $Y$의 모든 열린집합 $V$에 대해 역상 $f^{-1}(V)$가 $X$에서 열려 있음.
- **오일러 지표 (위상 불변량)**: 다면체 또는 곡면에서 $\chi = V - E + F$.
""",
        "key_formulas": [
            r"f \text{ 연속} \iff \forall V \in \mathcal{T}_Y,\ f^{-1}(V) \in \mathcal{T}_X",
            r"\chi = V - E + F = 2 - 2g \quad (\text{종수 } g\text{인 닫힌 곡면})",
        ],
        "example": {
            "problem": r"구(Sphere, 종수 $g=0$)와 위상동형인 정육면체의 꼭짓점($V$), 모서리($E$), 면($F$)으로 오일러 지표 $\chi$를 계산하시오.",
            "steps": [
                r"1. 정육면체: $V = 8$, $E = 12$, $F = 6$.",
                r"2. $\chi = V - E + F = 8 - 12 + 6 = 2 = 2 - 2(0)$입니다.",
            ],
            "answer": r"$\chi = 2$",
        },
        "practice": [
            {
                "id": "adv_topology_p1",
                "difficulty": "응용",
                "question": r"실수 집합 $\mathbb{R}$의 보통위상에서 무한 교집합 $\bigcap_{n=1}^{\infty} \left(-\frac{1}{n}, \frac{1}{n}\right)$의 결과와 위상적 성질은?",
                "options": [
                    r"$\{0\}$이며 열린집합이 아니다",
                    r"$\emptyset$이며 열린집합이다",
                    r"$\{0\}$이며 열린집합이다",
                    r"$(-1, 1)$이며 열린집합이다",
                ],
                "answer_index": 0,
                "explanation": r"모든 $n$에 대해 $0$만 공통으로 속하므로 교집합은 $\{0\}$이며, 이는 보통위상에서 닫힌집합이지 열린집합이 아닙니다(열린집합은 유한 교집합에 대해서만 닫혀 있습니다).",
                "misconceptions": {
                    1: {
                        "reason": r"$0$은 모든 구간 $(-\frac{1}{n}, \frac{1}{n})$에 포함되므로 공집합이 아닙니다.",
                        "weak_concept_id": "high_limit",
                    },
                    2: {
                        "reason": r"한 점 집합 $\{0\}$은 주변의 열린 구간을 포함할 수 없으므로 보통위상에서 열려 있지 않습니다.",
                        "weak_concept_id": "adv_topology",
                    },
                    3: {
                        "reason": r"교집합은 가장 작은 범위로 줄어들어야지 합집합처럼 $n=1$의 범위가 되지 않습니다.",
                        "weak_concept_id": "adv_topology",
                    },
                },
            },
            {
                "id": "adv_topology_p2",
                "difficulty": "응용",
                "question": r"구멍이 $1$개 뚫린 도넛 모양 곡면(원환면, Torus, $g=1$)의 오일러 지표 $\chi$는?",
                "options": [r"$0$", r"$2$", r"$-2$", r"$1$"],
                "answer_index": 0,
                "explanation": r"종수 $g=1$이므로 $\chi = 2 - 2g = 2 - 2(1) = 0$입니다.",
                "misconceptions": {
                    1: {
                        "reason": r"$2$는 구멍이 없는 구($g=0$)의 오일러 지표입니다.",
                        "weak_concept_id": "adv_topology",
                    },
                    2: {
                        "reason": r"$-2$는 구멍이 $2$개인 곡면($g=2$)의 오일러 지표입니다.",
                        "weak_concept_id": "adv_topology",
                    },
                    3: {
                        "reason": r"공식 $\chi = 2 - 2g$에서 $2g$ 대신 $g$만 뺐습니다.",
                        "weak_concept_id": "mid_algebra",
                    },
                },
            },
        ],
        "challenge": {
            "title": "위상적 성질로서의 연속상과 콤팩트성 보존",
            "proof_steps": [
                r"함수의 연속성($f^{-1}(V)$가 열림)만으로 다음 정리가 거리 함수 없이 증명됩니다:",
                r"연속함수 $f: X \to Y$에서 $X$가 콤팩트(또는 연결)이면 그 상 $f(X)$도 콤팩트(또는 연결)입니다.",
                r"이는 고교 미적분학의 **최대·최소 정리**와 **사잇값 정리**의 가장 일반적인 형태입니다!",
            ],
            "question": r"다음 중 열린 구간 $(0, 1)$과 닫힌 구간 $[0, 1]$이 서로 **위상동형(Homeomorphic)이 아닌** 가장 핵심적인 이유는?",
            "options": [
                r"$[0, 1]$은 콤팩트(Compact)하지만 $(0, 1)$은 콤팩트가 아니다",
                r"$[0, 1]$의 원소 개수가 $(0, 1)$보다 많기 때문이다",
                r"$(0, 1)$은 연결공간이 아니기 때문이다",
                r"$[0, 1]$은 길이가 유한하지만 $(0, 1)$은 무한하기 때문이다",
            ],
            "answer_index": 0,
            "explanation": r"위상동형사상은 콤팩트성을 보존합니다. 하이네-보렐 정리에 의해 $[0,1]$은 유계 닫힌집합이라 콤팩트이지만 $(0,1)$은 콤팩트가 아니므로 위상동형이 아닙니다.",
            "misconceptions": {
                1: {
                    "reason": r"두 집합의 기수(Cardinality)는 모두 비가산 무한($\mathfrak{c}$)으로 같습니다.",
                    "weak_concept_id": "adv_topology",
                },
                2: {
                    "reason": r"$(0, 1)$도 연결공간입니다.",
                    "weak_concept_id": "adv_topology",
                },
                3: {
                    "reason": r"길이는 위상 불변량이 아니며 둘 다 길이는 $1$로 같습니다.",
                    "weak_concept_id": "adv_topology",
                },
            },
        },
    },
}

CURRICULUM_ORDER: list[str] = list(MODULES.keys())

DIAGNOSTIC_QUESTIONS: list[dict[str, Any]] = [
    {
        "id": "diag_elem_1",
        "stage": "초등 수학 (4~6학년)",
        "module_id": "elem_fractions",
        "question": r"[초등 연산] $\frac{2}{3} \div \frac{4}{9}$의 값은?",
        "options": [r"$\frac{3}{2}$", r"$\frac{8}{27}$", r"$\frac{2}{3}$", r"$\frac{9}{6}$"],
        "answer_index": 0,
        "explanation": r"$\frac{2}{3} \times \frac{9}{4} = \frac{18}{12} = \frac{3}{2}$",
        "weak_concept_id": "elem_fractions",
    },
    {
        "id": "diag_elem_2",
        "stage": "초등 수학 (4~6학년)",
        "module_id": "elem_ratio_proportion",
        "question": r"[초등 비례] 비례식 $4 : 7 = \square : 21$에서 $\square$의 값은?",
        "options": [r"$12$", r"$14$", r"$18$", r"$9$"],
        "answer_index": 0,
        "explanation": r"$7 \times \square = 4 \times 21 = 84 \implies \square = 12$",
        "weak_concept_id": "elem_ratio_proportion",
    },
    {
        "id": "diag_1",
        "stage": "중등 수학",
        "module_id": "mid_algebra",
        "question": r"[중등 대수] 방정식 $2(x - 3) + 4 = 10$을 만족하는 $x$의 값은?",
        "options": [r"$6$", r"$4$", r"$5$", r"$8$"],
        "answer_index": 0,
        "explanation": r"$2x - 6 + 4 = 10 \implies 2x = 12 \implies x = 6$",
        "weak_concept_id": "mid_algebra",
    },
    {
        "id": "diag_2",
        "stage": "중등 수학",
        "module_id": "mid_pythagoras",
        "question": r"[중등 도형] 직각을 낀 두 변의 길이가 $6, 8$인 직각삼각형의 빗변의 길이는?",
        "options": [r"$10$", r"$14$", r"$\sqrt{28}$", r"$12$"],
        "answer_index": 0,
        "explanation": r"$\sqrt{6^2 + 8^2} = \sqrt{36 + 64} = 10$",
        "weak_concept_id": "mid_pythagoras",
    },
    {
        "id": "diag_3",
        "stage": "고등 수학",
        "module_id": "high_limit",
        "question": r"[고등 극한] $\lim_{x \to 1} \frac{x^2 - 1}{x - 1}$의 값은?",
        "options": [r"$2$", r"$0$", r"$1$", r"발산"],
        "answer_index": 0,
        "explanation": r"$\frac{(x-1)(x+1)}{x-1} = x+1 \to 2$",
        "weak_concept_id": "high_limit",
    },
    {
        "id": "diag_4",
        "stage": "고등 수학",
        "module_id": "high_derivative",
        "question": r"[고등 미분] 함수 $f(x) = x^3 - 3x$에 대하여 $f'(2)$의 값은?",
        "options": [r"$9$", r"$2$", r"$12$", r"$6$"],
        "answer_index": 0,
        "explanation": r"$f'(x) = 3x^2 - 3 \implies f'(2) = 12 - 3 = 9$",
        "weak_concept_id": "high_derivative",
    },
    {
        "id": "diag_5",
        "stage": "대학 기초 수학",
        "module_id": "uni_linear_alg",
        "question": r"[선형대수] 행렬 $A = \begin{pmatrix} 3 & 2 \\ 1 & 4 \end{pmatrix}$의 행렬식 $\det(A)$는?",
        "options": [r"$10$", r"$14$", r"$5$", r"$-10$"],
        "answer_index": 0,
        "explanation": r"$\det(A) = 3\cdot 4 - 2\cdot 1 = 10$",
        "weak_concept_id": "uni_linear_alg",
    },
    {
        "id": "diag_6",
        "stage": "대학 기초 수학",
        "module_id": "uni_ode",
        "question": r"[공업수학] 미분방정식 $\frac{dy}{dt} = 3y$, $y(0) = 2$의 해 $y(t)$는?",
        "options": [
            r"$2e^{3t}$",
            r"$3e^{2t}$",
            r"$2t^3$",
            r"$2e^{-3t}$",
        ],
        "answer_index": 0,
        "explanation": r"$y(t) = y(0)e^{kt} = 2e^{3t}$",
        "weak_concept_id": "uni_ode",
    },
    {
        "id": "diag_7",
        "stage": "심화 대학 수학",
        "module_id": "adv_complex",
        "question": r"[복소해석] 복소수 $(1 + i)^2$의 값은?",
        "options": [r"$2i$", r"$0$", r"$2$", r"$-2i$"],
        "answer_index": 0,
        "explanation": r"$(1+i)^2 = 1 + 2i + i^2 = 2i$",
        "weak_concept_id": "adv_complex",
    },
    {
        "id": "diag_8",
        "stage": "심화 대학 수학",
        "module_id": "adv_abstract_alg",
        "question": r"[현대대수] 덧셈군 $\mathbb{Z}_5$에서 원소 $\bar{3}$의 역원은?",
        "options": [r"$\bar{2}$", r"$\bar{3}$", r"$\bar{1}$", r"$\bar{4}$"],
        "answer_index": 0,
        "explanation": r"$\bar{3} + \bar{2} = \bar{5} = \bar{0} \pmod 5$",
        "weak_concept_id": "adv_abstract_alg",
    },
]

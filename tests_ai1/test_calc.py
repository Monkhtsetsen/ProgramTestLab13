import pytest

import calc

# [Оюутны засвар] AI-гийн тестийг устгаагүй: спекийг (лаб 0-40) КОД зөрчсөн тул xfail(strict=True)-ээр тэмдэглэв.
LAB_BUG = pytest.mark.xfail(
    strict=True, reason="calc.py алдаа: lab-ийн дээд хил 50 (спек: 0-40) — ValueError өгөхгүй"
)


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (95, "A"),
        (90, "A"),
        (89.99, "B"),
        (85, "B"),
        (80, "B"),
        (79.99, "C"),
        (75, "C"),
        (70, "C"),
        (69.99, "D"),
        (65, "D"),
        (60, "D"),
        (59.99, "F"),
        (30, "F"),
        (0.01, "F"),
        (0, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([90], 4.0),
        ([89.99], 3.0),
        ([80], 3.0),
        ([70], 2.0),
        ([60], 1.0),
        ([59.99], 0.0),
        ([0], 0.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 55], 2.0),
        ([90, 90, 90, 0], 3.0),
        ([100, 0], 2.0),
    ],
)
def test_gpa_average(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [[90, -1], [101], [50, 100.01, 70]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


def test_gpa_result_within_0_and_4():
    result = calc.gpa([0, 59.99, 60, 70, 80, 90, 100])
    assert 0 <= result <= 4


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # 100% tier
        (4.0, 15, 100),
        (3.8, 15, 100),
        (3.8, 30, 100),
        # just below 100% tier -> 70%
        (3.79, 15, 70),
        (3.8, 14, 70),
        (4.0, 12, 70),
        # 70% tier
        (3.4, 12, 70),
        (3.6, 20, 70),
        # just below 70% tier -> 50%
        (3.39, 12, 50),
        (3.4, 11, 50),
        (3.8, 11, 50),
        # 50% tier
        (3.0, 0, 50),
        (3.0, 100, 50),
        (3.5, 0, 50),
        # nothing
        (2.99, 20, 0),
        (2.0, 15, 0),
        (0.0, 0, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(4.0, 30), (3.8, 15), (3.4, 12), (3.0, 0), (0.0, 0)],
)
def test_scholarship_violation_always_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (-1, 15),
        (4.01, 15),
        (5, 15),
        (3.5, -1),
        (3.5, -100),
    ],
)
def test_scholarship_invalid_input_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize("gpa_val, credits", [(0, 0), (4, 0)])
def test_scholarship_valid_extremes_do_not_raise(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, False) in (0, 50, 70, 100)


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
        (9, 39, 9, 9, 29, 95),
    ],
)
def test_total_score_valid(att, lab, quiz1, quiz2, exam, expected):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == expected


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        # attendance 0-10
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (10.01, 0, 0, 0, 0),
        # lab 0-40
        (0, -1, 0, 0, 0),
        pytest.param(0, 40.01, 0, 0, 0, marks=LAB_BUG),
        pytest.param(0, 41, 0, 0, 0, marks=LAB_BUG),
        pytest.param(0, 45, 0, 0, 0, marks=LAB_BUG),
        pytest.param(0, 50, 0, 0, 0, marks=LAB_BUG),
        (0, 51, 0, 0, 0),
        # quiz1 0-10
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        # quiz2 0-10
        (0, 0, 0, -1, 0),
        (0, 0, 0, 11, 0),
        # exam 0-30
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 31),
        (0, 0, 0, 0, 30.01),
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@LAB_BUG
def test_total_score_lab_upper_bound_is_40():
    assert calc.total_score(0, 40, 0, 0, 0) == 40
    with pytest.raises(ValueError):
        calc.total_score(0, 41, 0, 0, 0)


@pytest.mark.parametrize("att", [0, 10])
@pytest.mark.parametrize("lab", [0, 20, 40, 41, 50])
@pytest.mark.parametrize("quiz1", [0, 10])
@pytest.mark.parametrize("quiz2", [0, 10])
@pytest.mark.parametrize("exam", [0, 30])
def test_total_score_result_always_between_0_and_100(request, att, lab, quiz1, quiz2, exam):
    # [Оюутны засвар] Олон parametrize-ийн нийлбэрээс зөвхөн lab>40 ба нийлбэр>100 болох хослол л
    # алдааг илрүүлдэг (бусад нь ногоон) — тэдгээрт л xfail-ийг динамикаар тавина.
    if lab > 40 and att + lab + quiz1 + quiz2 + exam > 100:
        request.applymarker(LAB_BUG)
    try:
        result = calc.total_score(att, lab, quiz1, quiz2, exam)
    except ValueError:
        return
    assert 0 <= result <= 100


# ===========================================================================
# Давталт 1 (Prompt 2): AI-гийн хамралтын тайлангаар нэмсэн тестүүд
# ===========================================================================

# ---------------------------------------------------------------------------
# letter_grade: more boundary and type cases
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "score, expected",
    [
        (90.0, "A"),
        (89.999, "B"),
        (89.0001, "B"),
        (80.0, "B"),
        (79.999, "C"),
        (70.0, "C"),
        (69.999, "D"),
        (60.0, "D"),
        (59.999, "F"),
        (0.0, "F"),
        (100.0, "A"),
        (99.999, "A"),
    ],
)
def test_letter_grade_fractional_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [0, 59.99, 60, 70, 80, 90, 100])
def test_letter_grade_returns_single_valid_letter(score):
    result = calc.letter_grade(score)
    assert isinstance(result, str)
    assert result in {"A", "B", "C", "D", "F"}


@pytest.mark.parametrize("score", [-0.0001, 100.0001, float("-inf"), float("inf")])
def test_letter_grade_tiny_and_infinite_out_of_range_raise(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    "lower, upper",
    [(0, 59.99), (60, 69.99), (70, 79.99), (80, 89.99), (90, 100)],
)
def test_letter_grade_same_letter_within_band(lower, upper):
    assert calc.letter_grade(lower) == calc.letter_grade(upper)


# ---------------------------------------------------------------------------
# gpa: more combinations and boundaries
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([89.99, 90], 3.5),
        ([59.99, 60], 0.5),
        ([69.99, 70], 1.5),
        ([79.99, 80], 2.5),
        ([100, 100, 100], 4.0),
        ([0, 0, 0], 0.0),
        ([90, 80, 70], 3.0),
        ([90, 80, 70, 60, 0], 2.0),
        ([100, 90, 89.99], 11 / 3),
    ],
)
def test_gpa_fractional_boundary_combinations(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_returns_float_in_range():
    result = calc.gpa([90, 80])
    assert isinstance(result, float)
    assert 0.0 <= result <= 4.0


def test_gpa_does_not_mutate_input():
    scores = [95, 85, 75]
    snapshot = list(scores)
    calc.gpa(scores)
    assert scores == snapshot


def test_gpa_order_independent():
    assert calc.gpa([95, 55, 75]) == pytest.approx(calc.gpa([55, 75, 95]))


@pytest.mark.parametrize("scores", [[-0.01], [100.01], [90, 80, -5], [0, 100, 101]])
def test_gpa_any_invalid_element_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ---------------------------------------------------------------------------
# scholarship: more boundaries and combinations
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (3.8, 14.99, 70),
        (3.7999, 15, 70),
        (3.4, 11.99, 50),
        (3.3999, 12, 50),
        (2.9999, 0, 0),
        (3.0, 11.99, 50),
        (4.0, 0, 50),
        (4.0, 11, 50),
        (4.0, 1000, 100),
        (3.4, 15, 70),
        (3.0, 15, 50),
        (2.99, 15, 0),
        (0.0, 1000, 0),
    ],
)
def test_scholarship_more_boundaries(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(4.0, 0), (0.0, 0), (3.8, 14.99), (3.4, 12), (2.99, 100)],
)
def test_scholarship_violation_zero_at_all_valid_extremes(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.0001, 0),
        (4.0001, 15),
        (4.01, -1),
        (-1, -1),
        (3.0, -0.01),
    ],
)
def test_scholarship_more_invalid_inputs_raise(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize("gpa_val", [0, 1, 2.5, 3, 3.4, 3.8, 4])
@pytest.mark.parametrize("credits", [0, 11, 12, 14, 15, 30])
@pytest.mark.parametrize("has_violation", [True, False])
def test_scholarship_result_is_allowed_value(gpa_val, credits, has_violation):
    result = calc.scholarship(gpa_val, credits, has_violation)
    assert result in (0, 50, 70, 100)
    if has_violation:
        assert result == 0


@pytest.mark.parametrize("credits", [0, 12, 15, 30])
def test_scholarship_monotonic_in_gpa(credits):
    gpas = [0, 2.99, 3.0, 3.39, 3.4, 3.79, 3.8, 4.0]
    results = [calc.scholarship(g, credits, False) for g in gpas]
    assert results == sorted(results)


@pytest.mark.parametrize("gpa_val", [3.0, 3.4, 3.8, 4.0])
def test_scholarship_monotonic_in_credits(gpa_val):
    credits_list = [0, 11, 11.99, 12, 14, 14.99, 15, 30]
    results = [calc.scholarship(gpa_val, c, False) for c in credits_list]
    assert results == sorted(results)


# ---------------------------------------------------------------------------
# total_score: each field's lower/upper bound, fractions, combinations
# ---------------------------------------------------------------------------

FIELD_LIMITS = [
    ("att", 0, 10),
    ("lab", 0, 40),
    ("quiz1", 0, 10),
    ("quiz2", 0, 10),
    ("exam", 0, 30),
]
FIELD_ORDER = ["att", "lab", "quiz1", "quiz2", "exam"]


def _args(**overrides):
    base = {name: 0 for name in FIELD_ORDER}
    base.update(overrides)
    return [base[name] for name in FIELD_ORDER]


@pytest.mark.parametrize("name, low, high", FIELD_LIMITS)
def test_total_score_each_field_lower_bound_ok(name, low, high):
    assert calc.total_score(*_args(**{name: low})) == low


@pytest.mark.parametrize("name, low, high", FIELD_LIMITS)
def test_total_score_each_field_upper_bound_ok(name, low, high):
    assert calc.total_score(*_args(**{name: high})) == high


@pytest.mark.parametrize("name, low, high", FIELD_LIMITS)
def test_total_score_each_field_just_inside_upper_ok(name, low, high):
    value = high - 0.01
    assert calc.total_score(*_args(**{name: value})) == pytest.approx(value)


@pytest.mark.parametrize("name, low, high", FIELD_LIMITS)
def test_total_score_each_field_just_below_lower_raises(name, low, high):
    with pytest.raises(ValueError):
        calc.total_score(*_args(**{name: low - 0.01}))


@pytest.mark.parametrize("name, low, high", FIELD_LIMITS)
def test_total_score_each_field_just_above_upper_raises(request, name, low, high):
    if name == "lab":  # [Оюутны засвар] код спекийг зөрчсөн (lab>40 хүлээн авна)
        request.applymarker(LAB_BUG)
    with pytest.raises(ValueError):
        calc.total_score(*_args(**{name: high + 0.01}))


@pytest.mark.parametrize("name, low, high", FIELD_LIMITS)
def test_total_score_each_field_above_upper_with_others_max_raises(request, name, low, high):
    if name == "lab":  # [Оюутны засвар] код спекийг зөрчсөн (lab>40 хүлээн авна)
        request.applymarker(LAB_BUG)
    maxed = {n: h for n, _, h in FIELD_LIMITS}
    maxed[name] = high + 1
    with pytest.raises(ValueError):
        calc.total_score(*[maxed[n] for n in FIELD_ORDER])


@LAB_BUG  # [Оюутны засвар]
@pytest.mark.parametrize("lab", [40.5, 42, 45, 49.99, 50])
def test_total_score_lab_between_40_and_50_raises(lab):
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)


@LAB_BUG  # [Оюутны засвар]
@pytest.mark.parametrize("lab", [40.01, 45, 50])
def test_total_score_never_exceeds_100_with_max_others(lab):
    try:
        result = calc.total_score(10, lab, 10, 10, 30)
    except ValueError:
        return
    assert result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (9.5, 39.5, 9.5, 9.5, 29.5, 97.5),
        (0.5, 0.5, 0.5, 0.5, 0.5, 2.5),
        (10, 40, 10, 10, 29.99, 99.99),
        (7.25, 33.75, 8.5, 6.5, 22, 78.0),
    ],
)
def test_total_score_fractional_values(att, lab, quiz1, quiz2, exam, expected):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == pytest.approx(expected)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, -1, -1, -1, -1),
        (11, 41, 11, 11, 31),
        (10, 40, 10, 10, 31),
        (11, 40, 10, 10, 30),
        (10, 40, 11, 10, 30),
        (10, 40, 10, 11, 30),
        (0, 0, -0.01, 10.01, 0),
    ],
)
def test_total_score_multiple_invalid_fields_raise(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize("att", [0, 5, 10])
@pytest.mark.parametrize("lab", [0, 20, 39.99, 40])
@pytest.mark.parametrize("quiz1", [0, 10])
@pytest.mark.parametrize("quiz2", [0, 10])
@pytest.mark.parametrize("exam", [0, 15, 30])
def test_total_score_valid_grid_equals_sum_and_in_range(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == pytest.approx(att + lab + quiz1 + quiz2 + exam)
    assert 0 <= result <= 100


def test_total_score_max_total_maps_to_grade_a():
    assert calc.letter_grade(calc.total_score(10, 40, 10, 10, 30)) == "A"

import pytest

# [Оюутны засвар] AI модулийн нэрийг "lab13" гэж таамагласан (ModuleNotFoundError) — бодит нэр нь calc.
from calc import letter_grade, gpa, scholarship, total_score


# ==========================================
# 1. LETTER_GRADE TESTS
# ==========================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, -0.01, 100.01, 101])
def test_letter_grade_invalid_score(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ==========================================
# 2. GPA TESTS
# ==========================================

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 50], 2.0),
    ],
)
def test_gpa_calculation(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize(
    "scores",
    [
        [],
    ],
)
def test_gpa_empty_list(scores):
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize(
    "scores",
    [
        [-1],
        [101],
        [90, -5],
        [80, 120],
    ],
)
def test_gpa_invalid_scores(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# ==========================================
# 3. SCHOLARSHIP TESTS
# ==========================================

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        # 100% scholarship
        (4.0, 15, False, 100),
        (3.8, 15, False, 100),
        (3.9, 20, False, 100),

        # 70% scholarship
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.5, 12, False, 70),

        # 50% scholarship
        (3.39, 12, False, 50),
        (3.0, 0, False, 50),
        (3.2, 10, False, 50),

        # No scholarship
        (2.99, 15, False, 0),
        (2.0, 10, False, 0),
        (3.8, 14, False, 70),

        # Violation overrides all conditions
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
    ],
)
def test_scholarship_conditions(
    gpa_val, credits, violation, expected
):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (4.01, 15),
        (3.5, -1),
    ],
)
def test_scholarship_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


# ==========================================
# 4. TOTAL_SCORE TESTS
# ==========================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 10, 0, 20),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_calculation(
    att, lab, quiz1, quiz2, exam, expected
):
    assert total_score(att, lab, quiz1, quiz2, exam) == expected


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        (5, 20, -1, 5, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid_inputs(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)


# ==========================================
# 5. TOTAL_SCORE BOUNDARY TESTS
# ==========================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (10, 40, 10, 10, 30),
        (0, 0, 0, 0, 0),
    ],
)
def test_total_score_boundaries(att, lab, quiz1, quiz2, exam):
    result = total_score(att, lab, quiz1, quiz2, exam)

    assert 0 <= result <= 100


# ==========================================
# 6. TOTAL_SCORE MAXIMUM LAB LIMIT
# ==========================================

@pytest.mark.xfail(  # [Оюутны засвар] КОД спекийг зөрчсөн — тестийг устгаагүй
    strict=True, reason="calc.py алдаа: lab-ийн дээд хил 50 (спек: 0-40) — ValueError өгөхгүй"
)
def test_total_score_lab_maximum_is_40():
    with pytest.raises(ValueError):
        total_score(10, 41, 10, 10, 30)


# ===========================================================================
# Давталт 1 (Prompt 2): AI-гийн хамралтын тайлангаар нэмсэн тестүүд
# ===========================================================================

# ==========================================
# 7. LETTER_GRADE FRACTIONAL BOUNDARIES
# ==========================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (59.999, "F"),
        (60.001, "D"),
        (69.999, "D"),
        (70.001, "C"),
        (79.999, "C"),
        (80.001, "B"),
        (89.999, "B"),
        (90.001, "A"),
        (99.999, "A"),
        (0.001, "F"),
    ],
)
def test_letter_grade_fractional_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [-0.001, 100.001]
)
def test_letter_grade_fractional_out_of_range(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ==========================================
# 8. GPA MIXED AND FRACTIONAL SCORES
# ==========================================

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([89.99, 90.00], 3.5),
        ([79.99, 80.00], 2.5),
        ([69.99, 70.00], 1.5),
        ([59.99, 60.00], 0.5),
        ([100, 0], 2.0),
        ([90, 90, 90], 4.0),
        ([60, 60, 60], 1.0),
    ],
)
def test_gpa_fractional_and_mixed_scores(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


# ==========================================
# 9. SCHOLARSHIP FRACTIONAL GPA BOUNDARIES
# ==========================================

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (3.7999, 15, False, 70),
        (3.8000, 15, False, 100),
        (3.8001, 15, False, 100),

        (3.3999, 12, False, 50),
        (3.4000, 12, False, 70),
        (3.4001, 12, False, 70),

        (2.9999, 20, False, 0),
        (3.0000, 0, False, 50),
        (3.0001, 0, False, 50),
    ],
)
def test_scholarship_fractional_gpa_boundaries(
    gpa_val, credits, violation, expected
):
    assert scholarship(gpa_val, credits, violation) == expected


# ==========================================
# 10. SCHOLARSHIP CREDIT BOUNDARIES
# ==========================================

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (4.0, 14.99, 70),
        (4.0, 15.00, 100),
        (4.0, 15.01, 100),

        (3.5, 11.99, 50),
        (3.5, 12.00, 70),
        (3.5, 12.01, 70),

        (3.0, 0, 50),
        (3.0, 0.01, 50),
    ],
)
def test_scholarship_credit_boundaries(
    gpa_val, credits, expected
):
    assert scholarship(gpa_val, credits, False) == expected


# ==========================================
# 11. SCHOLARSHIP VIOLATION PRIORITY
# ==========================================

@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (4.0, 15),
        (3.8, 15),
        (3.4, 12),
        (3.0, 0),
        (2.0, 10),
    ],
)
def test_scholarship_violation_overrides_all_conditions(
    gpa_val, credits
):
    assert scholarship(gpa_val, credits, True) == 0


# ==========================================
# 12. SCHOLARSHIP INVALID FRACTIONAL INPUTS
# ==========================================

@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.001, 15),
        (4.001, 15),
        (3.5, -0.001),
        (0, -0.01),
    ],
)
def test_scholarship_fractional_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


# ==========================================
# 13. TOTAL_SCORE INDIVIDUAL FIELD BOUNDARIES
# ==========================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (0, 20, 5, 5, 15),
        (10, 20, 5, 5, 15),

        (5, 0, 5, 5, 15),
        (5, 40, 5, 5, 15),

        (5, 20, 0, 5, 15),
        (5, 20, 10, 5, 15),

        (5, 20, 5, 0, 15),
        (5, 20, 5, 10, 15),

        (5, 20, 5, 5, 0),
        (5, 20, 5, 5, 30),
    ],
)
def test_total_score_each_field_min_max(
    att, lab, quiz1, quiz2, exam
):
    result = total_score(att, lab, quiz1, quiz2, exam)

    assert result == att + lab + quiz1 + quiz2 + exam
    assert 0 <= result <= 100


# ==========================================
# 14. TOTAL_SCORE FRACTIONAL BOUNDARIES
# ==========================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (0.001, 20, 5, 5, 15),
        (9.999, 20, 5, 5, 15),

        (5, 0.001, 5, 5, 15),
        (5, 39.999, 5, 5, 15),

        (5, 20, 0.001, 5, 15),
        (5, 20, 9.999, 5, 15),

        (5, 20, 5, 0.001, 15),
        (5, 20, 5, 9.999, 15),

        (5, 20, 5, 5, 0.001),
        (5, 20, 5, 5, 29.999),
    ],
)
def test_total_score_fractional_boundaries(
    att, lab, quiz1, quiz2, exam
):
    result = total_score(att, lab, quiz1, quiz2, exam)

    assert result == pytest.approx(att + lab + quiz1 + quiz2 + exam)
    assert 0 <= result <= 100


# ==========================================
# 15. TOTAL_SCORE FRACTIONAL INVALID INPUTS
# ==========================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-0.001, 20, 5, 5, 15),
        (10.001, 20, 5, 5, 15),

        (5, -0.001, 5, 5, 15),
        pytest.param(  # [Оюутны засвар] КОД спекийг зөрчсөн — устгаагүй
            5, 40.001, 5, 5, 15,
            marks=pytest.mark.xfail(strict=True, reason="calc.py алдаа: lab-ийн дээд хил 50 (спек: 0-40) — ValueError өгөхгүй"),
        ),

        (5, 20, -0.001, 5, 15),
        (5, 20, 10.001, 5, 15),

        (5, 20, 5, -0.001, 15),
        (5, 20, 5, 10.001, 15),

        (5, 20, 5, 5, -0.001),
        (5, 20, 5, 5, 30.001),
    ],
)
def test_total_score_fractional_invalid_inputs(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)


# ==========================================
# 16. INVALID INPUT TYPES
# ==========================================

@pytest.mark.parametrize(
    "score",
    ["90", None, "A"]
)
def test_letter_grade_invalid_types(score):
    with pytest.raises(TypeError):
        letter_grade(score)


@pytest.mark.parametrize(
    "scores",
    [
        [None],
        ["90"],
        ["A"],
    ],
)
def test_gpa_invalid_score_types(scores):
    with pytest.raises(TypeError):
        gpa(scores)


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        ("3.8", 15),
        (None, 15),
        (3.8, "15"),
        (3.8, None),
    ],
)
def test_scholarship_invalid_types(gpa_val, credits):
    with pytest.raises(TypeError):
        scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        ("10", 20, 5, 5, 15),
        (None, 20, 5, 5, 15),
        (5, "20", 5, 5, 15),
        (5, 20, None, 5, 15),
        (5, 20, 5, "5", 15),
        (5, 20, 5, 5, None),
    ],
)
def test_total_score_invalid_types(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(TypeError):
        total_score(att, lab, quiz1, quiz2, exam)

"""Hypothesis-ийн шинж чанарт суурилсан тестүүд — calc.py-гийн толгойн тайлбар (спецификаци) дээр үндэслэв.

Ашигласан шинж чанарын төрлүүд:
  [OUT]   гаралтын олонлог      — буцаах утга зөвшөөрөгдсөн олонлогт багтана
  [ERR]   алдааны гэрээ         — спекийн мужаас гадуур оролт ValueError өгнө
  [MONO]  монотон               — оролт өсөхөд гаралт буурахгүй
  [RANGE] муж / инвариант       — гаралт заасан мужид, тодорхой томьёогоор
  [META]  метаморф              — оролтыг хувиргахад гаралт урьдчилан мэдэгдэх байдлаар өөрчлөгдөнө
"""
import pytest
from hypothesis import example, given, strategies as st

import calc

GRADES = ["F", "D", "C", "B", "A"]  # бага -> их
RANK = {g: i for i, g in enumerate(GRADES)}


def num(lo, hi):
    """[lo, hi] мужийн бүхэл ба бутархай тоо."""
    return st.one_of(
        st.integers(min_value=lo, max_value=hi),
        st.floats(min_value=lo, max_value=hi, allow_nan=False, allow_infinity=False),
    )


def outside(lo, hi, far=10**6):
    """[lo, hi]-аас ГАДУУР — доод БА дээд талд, өргөн мужаар (бүхэл ба бутархай)."""
    return st.one_of(
        st.integers(min_value=-far, max_value=lo - 1),
        st.integers(min_value=hi + 1, max_value=far),
        st.floats(min_value=-far, max_value=lo, exclude_max=True, allow_nan=False),
        st.floats(min_value=hi, max_value=far, exclude_min=True, allow_nan=False),
    )


scores = num(0, 100)


# ---------------------------------------------------------------- letter_grade

@given(score=scores)
def test_letter_grade_in_valid_set(score):
    # [OUT] 0..100 оноо үргэлж A-F-ийн аль нэг
    assert calc.letter_grade(score) in set(GRADES)


@given(score=outside(0, 100))
def test_letter_grade_out_of_range_raises(score):
    # [ERR] 0..100-аас гадуур бол ValueError
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(a=scores, b=scores)
def test_letter_grade_monotonic(a, b):
    # [MONO] өндөр оноо хэзээ ч бага үсгэн дүн авахгүй
    lo, hi = min(a, b), max(a, b)
    assert RANK[calc.letter_grade(lo)] <= RANK[calc.letter_grade(hi)]


# ------------------------------------------------------------------------- gpa

@given(xs=st.lists(scores, min_size=1, max_size=30))
def test_gpa_in_range(xs):
    # [RANGE] голч 0..4 мужид
    assert 0 <= calc.gpa(xs) <= 4


@given(xs=st.lists(scores, min_size=1, max_size=30), data=st.data())
def test_gpa_metamorphic_permute_and_duplicate(xs, data):
    # [META] дарааллыг сольсон ч, жагсаалтыг давхардуулсан ч голч өөрчлөгдөхгүй
    base = calc.gpa(xs)
    shuffled = data.draw(st.permutations(xs))
    assert calc.gpa(shuffled) == pytest.approx(base)
    assert calc.gpa(xs + xs) == pytest.approx(base)


def test_gpa_empty_raises():
    # [ERR] хоосон жагсаалт ValueError
    with pytest.raises(ValueError):
        calc.gpa([])


@given(xs=st.lists(scores, max_size=10), bad=outside(0, 100), data=st.data())
def test_gpa_with_invalid_score_raises(xs, bad, data):
    # [ERR] жагсаалтад нэг ч хүчингүй оноо байвал ValueError
    pos = data.draw(st.integers(min_value=0, max_value=len(xs)))
    with pytest.raises(ValueError):
        calc.gpa(xs[:pos] + [bad] + xs[pos:])


# ----------------------------------------------------------------- scholarship

gpas = num(0, 4)
credits = num(0, 300)


@given(g=gpas, c=credits, v=st.booleans())
def test_scholarship_in_valid_set(g, c, v):
    # [OUT] тэтгэлэг зөвхөн {0, 50, 70, 100}
    assert calc.scholarship(g, c, v) in {0, 50, 70, 100}


@given(g=gpas, c=credits)
def test_scholarship_violation_gives_zero(g, c):
    # [RANGE/инвариант] зөрчилтэй бол gpa, кредитээс үл хамааран 0
    assert calc.scholarship(g, c, True) == 0


@given(g1=gpas, g2=gpas, c1=credits, c2=credits)
def test_scholarship_monotonic(g1, g2, c1, c2):
    # [MONO] gpa ба кредит хоёул өсөхөд тэтгэлэг буурахгүй
    lo = calc.scholarship(min(g1, g2), min(c1, c2), False)
    hi = calc.scholarship(max(g1, g2), max(c1, c2), False)
    assert lo <= hi


@given(g=outside(0, 4), c=credits, v=st.booleans())
def test_scholarship_bad_gpa_raises(g, c, v):
    # [ERR] gpa 0..4-өөс гадуур бол ValueError
    with pytest.raises(ValueError):
        calc.scholarship(g, c, v)


negative = st.one_of(
    st.integers(min_value=-10**6, max_value=-1),
    st.floats(min_value=-10**6, max_value=0, exclude_max=True, allow_nan=False),
)


@given(g=gpas, c=negative, v=st.booleans())
def test_scholarship_negative_credits_raises(g, c, v):
    # [ERR] сөрөг кредит ValueError
    with pytest.raises(ValueError):
        calc.scholarship(g, c, v)


# ----------------------------------------------------------------- total_score
# Спек: ирц 0-10, лаб 0-40, сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.

LIMITS = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}
valid = {name: num(lo, hi) for name, (lo, hi) in LIMITS.items()}


@given(**valid)
def test_total_score_in_range_and_is_sum(att, lab, quiz1, quiz2, exam):
    # [RANGE] хүчинтэй оролтод нийлбэр буцааж, 0..100 мужид байна
    total = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert total == pytest.approx(att + lab + quiz1 + quiz2 + exam)
    assert 0 <= total <= 100


@given(**valid, data=st.data())
def test_total_score_metamorphic_add_points(att, lab, quiz1, quiz2, exam, data):
    # [META] нэг талбарт d оноо нэмбэл (мужид нь багтаж байвал) нийлбэр яг d-ээр өснө
    args = dict(att=att, lab=lab, quiz1=quiz1, quiz2=quiz2, exam=exam)
    field = data.draw(st.sampled_from(sorted(LIMITS)))
    room = LIMITS[field][1] - args[field]
    d = data.draw(st.floats(min_value=0, max_value=room, allow_nan=False))
    before = calc.total_score(**args)
    old = args[field]
    args[field] = min(old + d, LIMITS[field][1])  # бутархайн бөөрөнхийлөлтөөс болж хилээс хэтрэхгүй
    d = args[field] - old
    assert calc.total_score(**args) == pytest.approx(before + d)


# [ERR] Алдааны гэрээг ТАЛБАР БҮРД: нэг талбарыг мужаас гадуур (доод БА дээд тал, өргөн муж),
# бусдыг нь хүчинтэй мужид нь үүсгэнэ.

def _assert_field_rejected(field, bad, others):
    args = {**others, field: bad}
    with pytest.raises(ValueError):
        calc.total_score(**args)


def _others(field):
    return st.fixed_dictionaries({k: v for k, v in valid.items() if k != field})


@given(bad=outside(*LIMITS["att"]), others=_others("att"))
def test_total_score_att_out_of_range_raises(bad, others):
    _assert_field_rejected("att", bad, others)


@pytest.mark.xfail(
    strict=True,
    reason="calc.py алдаа: lab-ийн дээд хил 50 (спек: 0-40) — total_score(0, 41, 0, 0, 0) ValueError өгөхгүй",
)
@given(bad=outside(*LIMITS["lab"]), others=_others("lab"))
@example(bad=41, others={"att": 0, "quiz1": 0, "quiz2": 0, "exam": 0})  # results/hypothesis-bug.txt-ийн сөрөг жишээ
def test_total_score_lab_out_of_range_raises(bad, others):
    _assert_field_rejected("lab", bad, others)


@given(bad=negative, others=_others("lab"))
def test_total_score_lab_below_range_raises(bad, others):
    # Дээрх xfail тест @example-ээр шууд унадаг тул бусад утгыг ажиллуулахгүй — lab-ийн гэрээний
    # ажиллаж буй (доод) талыг тусад нь хамгаална, эс бөгөөс энэ тал эвдэрвэл анзаарагдахгүй.
    _assert_field_rejected("lab", bad, others)


@given(bad=outside(*LIMITS["quiz1"]), others=_others("quiz1"))
def test_total_score_quiz1_out_of_range_raises(bad, others):
    _assert_field_rejected("quiz1", bad, others)


@given(bad=outside(*LIMITS["quiz2"]), others=_others("quiz2"))
def test_total_score_quiz2_out_of_range_raises(bad, others):
    _assert_field_rejected("quiz2", bad, others)


@given(bad=outside(*LIMITS["exam"]), others=_others("exam"))
def test_total_score_exam_out_of_range_raises(bad, others):
    _assert_field_rejected("exam", bad, others)

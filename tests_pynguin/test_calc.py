#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"<\x9ab\xabs\xd5l\x06\xecE+\xb5\xbd[\xaa")


def test_1():
    var_20 = True
    var_36 = calc_.scholarship(gpa_val=var_20, credits=True, has_violation=None)
    assert var_36 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores={})


def test_2():
    var_20 = False
    var_46 = calc_.total_score(
        att=var_20, lab=var_20, quiz1=var_20, quiz2=var_20, exam=var_20
    )
    assert var_46 == 0


def test_3():
    var_70 = calc_.scholarship(gpa_val=3, credits=False, has_violation=None)
    assert var_70 == 50


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\xd3\xb7I\x15B\x01\x1a")


def test_5():
    var_70 = calc_.scholarship(gpa_val=3, credits=False, has_violation=None)
    assert var_70 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=var_70, lab=var_70, quiz1="dRTOU", quiz2=None, exam=())


def test_6():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-6508.85,
            credits={},
            has_violation=lambda *args, **kwargs: [2640, "_9w][)8 .O`p", 3.8],
        )


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"I^\xc1F\x05\xe0q\xdd\x1e(a`\xe9u")


def test_8():
    var_12 = calc_.gpa(scores={True})
    assert var_12 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_20 = calc_.scholarship(gpa_val=True, credits=var_12, has_violation=-5256)
    assert var_20 == 0


def test_9():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-2237)


def test_10():
    var_20 = 1613.62
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3.8, lab=var_20, quiz1=(), quiz2=1824.69, exam={1, 2895.42}
        )


def test_11():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-31, has_violation=730.0)


def test_12():
    var_20 = -433.4
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3.8, lab=var_20, quiz1=(), quiz2=1824.69, exam={1, 2895.42}
        )


def test_13():
    var_20 = 1613.62
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_20, credits=var_20, has_violation=var_20)


def test_14():
    var_21 = tuple
    var_22 = hash
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1194.97, lab=var_21, quiz1=var_21, quiz2=var_22, exam=var_21
        )


def test_15():
    var_12 = calc_.gpa(scores={True})
    assert var_12 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_20 = calc_.scholarship(gpa_val=var_12, credits=var_12, has_violation=var_12)
    assert var_20 == 0


def test_16():
    var_20 = True
    var_27 = str
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_20, lab=var_20, quiz1=19, quiz2=var_27, exam=(-3521.3, -2376)
        )


def test_17():
    var_20 = False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_20, lab=var_20, quiz1=var_20, quiz2=var_20, exam=-2620.62
        )


@pytest.mark.xfail(strict=True)
def test_18():
    var_12 = calc_.gpa(scores=b"T")
    assert var_12 == pytest.approx(3.0, abs=0.01, rel=0.01)
    var_20 = str
    calc_.total_score(att=var_20, lab=var_20, quiz1=var_12, quiz2=var_20, exam=var_20)


def test_19():
    var_20 = False
    var_61 = calc_.total_score(
        att=var_20, lab=var_20, quiz1=var_20, quiz2=var_20, exam=var_20
    )
    assert var_61 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_61, lab=var_61, quiz1=var_20, quiz2=-1838, exam=str)


def test_20():
    var_20 = True
    var_61 = calc_.total_score(
        att=var_20, lab=var_20, quiz1=var_20, quiz2=var_20, exam=var_20
    )
    assert var_61 == 5
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=var_20,
            quiz1=-1013.94,
            quiz2={"Ирц 0-10 хооронд": var_61, "Ирц 0-10 хооронд": ")c", "C": -355.01},
            exam=3,
        )


def test_21():
    var_20 = False
    var_87 = calc_.total_score(
        att=var_20, lab=var_20, quiz1=var_20, quiz2=var_20, exam=3.8
    )
    assert var_87 == pytest.approx(3.8, abs=0.01, rel=0.01)
    var_88 = calc_.scholarship(gpa_val=var_87, credits=var_87, has_violation=())
    assert var_88 == 50


def test_22():
    var_20 = True
    var_61 = calc_.total_score(
        att=var_20, lab=var_20, quiz1=var_20, quiz2=var_20, exam=var_20
    )
    assert var_61 == 5
    var_62 = calc_.total_score(
        att=var_61, lab=var_61, quiz1=var_20, quiz2=var_61, exam=var_20
    )
    with pytest.raises(ValueError):
        calc_.total_score(att=var_61, lab=var_62, quiz1=False, quiz2=var_62, exam="Py")


def test_23():
    var_20 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_20, lab=var_20, quiz1=var_20, quiz2=var_20, exam=2503)


def test_24():
    var_20 = False
    var_102 = calc_.total_score(
        att=var_20, lab=var_20, quiz1=var_20, quiz2=var_20, exam=3.8
    )
    assert var_102 == pytest.approx(3.8, abs=0.01, rel=0.01)
    var_103 = calc_.scholarship(gpa_val=var_102, credits=var_102, has_violation=())
    assert var_103 == 50
    var_104 = calc_.scholarship(gpa_val=var_102, credits=var_103, has_violation=None)
    assert var_104 == 100
    with pytest.raises(ValueError):
        calc_.gpa(scores=False)

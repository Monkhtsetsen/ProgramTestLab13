# Лаб 13: Автомат тест үүсгэлт — Pynguin, Hypothesis, LLM

**Овог нэр:** Түмэннасан Мөнхцэцэн
**Оюутны код:** B232270025

```
$ python3 --version
Python 3.14.4
$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

Орчин: Windows 11 + WSL2 (Ubuntu), `venv` дотор Python 3.14.4. `calc.py`-г Starter commit-оос хойш өөрчлөөгүй.

---

## Хэсэг A: Pynguin — хайлтад суурилсан үүсгэлт

Ажиллуулсан командууд:

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin \
        --maximum-search-time 60 -v --no-rich 2>&1 | tee results/pynguin-run.txt
pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing \
       --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
python covpct.py results/cov-pynguin.json
```

`-v --no-rich` тугийг нэмсэн: эдгээргүйгээр Pynguin терминалд юу ч хэвлэдэггүй тул `results/pynguin-run.txt` хоосон гарч байсан. `-v`-тэй үед хайлтын явц, мутацын тайлан бүтэн лог болж хадгалагдана.

### Үр дүн

- Pynguin **25 тест** үүсгэсэн (`tests_pynguin/test_calc.py`).
- pytest: **24 passed, 1 xfailed** (`results/pytest-pynguin.txt`).
- `covpct.py`:
  ```
  results/cov-pynguin.json: Line 38/39 = 97.4%  Branch 29/30 = 96.7%
  ```
- Хамрагдаагүй цорын ганц мөр: **53** — `scholarship`-ийн `return 70` (gpa 3.4–3.8 ба credits ≥ 12 тохиолдол). Pynguin санамсаргүй хайлтаар энэ хослолыг олж чадаагүй.

### Үүссэн тестийн ажиглалт

1. **`test_20`** — `total_score(True, True, True, True, True)` дуудаад `assert var_61 == 5` гэж шалгасан. Pynguin `bool`-ыг тоо болгон ашиглаж, кодын **одоо буцааж буй** утгыг (5) л тэмдэглэсэн. Энэ бол regression маягийн assertion: «код одоо 5 буцааж байна» гэж бичдэг болохоос «5 байх ёстой» гэдгийг спецификациас гаргаагүй. Хүн ийм тест бичихдээ утга учиртай оноо сонгож (жишээ нь 10, 40, 10, 10, 30 → 100), хүлээгдэх утгыг спекээс өөрөө тооцоолно.
2. **`test_24`** — `total_score(..., exam=3.8)`-ийн үр дүнг (3.8) `scholarship`-д `gpa_val` болгон, өөр дуудлагын үр дүнг (50) `credits` болгон дамжуулж `== 100` гэж assert хийсэн. Функцуудыг утга учиргүйгээр гинжлэн холбосон нь хамралт нэмэх зорилготой — бодит хэрэглээний сценари биш. Хувьсагчийн нэр (`var_102`, `var_103`) ч юу шалгаж байгааг хэлэхгүй.
3. **`test_10`, `test_16`, `test_6`** — `quiz1=()`, `exam={1, 2895.42}`, `quiz2=str`, `has_violation=lambda ...` гэх мэт спекэд байхгүй төрлүүдийг дамжуулсан. Эдгээр нь зөвхөн `pytest.raises(ValueError)` шалгадаг бөгөөд ValueError нь эхний хүчингүй талбараас (жишээ нь `lab=1613.62`, `quiz1=19`) үүсдэг тул бусад аргументууд огт шалгагддаггүй. Хүний бичсэн тест харин нэг тестээр нэг талбарыг зорилготойгоор, хилийн утгаар нь шалгана.

### Яагаад `test_18` дээр `@pytest.mark.xfail(strict=True)` тавьсан бэ

```python
@pytest.mark.xfail(strict=True)
def test_18():
    var_12 = calc_.gpa(scores=b"T")      # b"T" == [84] -> "B" -> 3.0
    assert var_12 == pytest.approx(3.0, abs=0.01, rel=0.01)
    var_20 = str
    calc_.total_score(att=var_20, lab=var_20, quiz1=var_12, quiz2=var_20, exam=var_20)
```

`att=str` (класс өөрөө) үед `total_score`-ийн эхний харьцуулалт `str < 0` нь
`TypeError: '<' not supported between instances of 'type' and 'int'` өгнө. Pynguin тест үүсгэх явцад
ValueError биш **өөр төрлийн exception** гарсныг ажиглаад, тестийг «энд exception гарна» гэж хүлээсэн
xfail болгон тэмдэглэсэн. Энэ нь калькуляторын алдаа **биш**: спецификаци зөвхөн тоон оролтыг тодорхойлдог,
`str` төрөл дамжуулсан нь буруу хэрэглээ. `strict=True` тул хэрэв энэ дуудлага ирээдүйд exception
өгөхөө больвол (XPASS) тест улаан болно.

### Pynguin нуугдсан алдааг олсон уу?

**Үгүй.** 25 тест бүгд ногоон (xfail-ээс бусад), аль нь ч спецификацийг зөрчсөн зан төлөвийг илрүүлээгүй.
Pynguin-ий assertion-ууд кодын **одоогийн** зан төлөвийг тэмдэглэдэг (regression oracle) — спецификацийг
мэдэхгүй тул «энэ утга буруу» гэж хэлэх боломж зарчмын хувьд байхгүй: алдаатай оролтыг санамсаргүй
таарсан ч гарсан утгыг нь «зөв» гэж assert хийгээд хадгалах байсан. Энэ удаагийн ажиллуулалтад
`total_score`-ийн буцаасан утгуудыг (0, 5, 3.8) assert хийсэн нь бүгд спекийн 0–100 мужид багтах тул алдаатай
зан төлөвийг «зөв» гэж хадгалсан тест үүсээгүй.

Хамралт өндөр (Line 97.4%, Branch 96.7%) гарсан нь бараг бүх мөр, салаа **ажилласан** гэсэн үг болохоос
үр дүн нь спекийн дагуу **зөв эсэхийг шалгасан** гэсэн үг биш. Салааны хамралт нь `if` бүрийн үнэн/худал
талыг нэг удаа л ажиллуулахыг шаарддаг — хилийн тогтмол буруу байсан ч хил орчмын утгыг тестлэхийг
албаддаггүй. Иймд өндөр хамралт = алдаагүй гэсэн баталгаа биш.

---

## Хэсэг B: Hypothesis — шинж чанарт суурилсан тест

Файл: `tests_hypothesis/test_properties.py` — **20 шинж чанар, 5 өөр төрөл** (B1 үед 19; B2-д доорх
шалтгаанаар `test_total_score_lab_below_range_raises` нэмсэн):

| Төрөл | Шинж чанарууд |
|---|---|
| Гаралтын олонлог | `test_letter_grade_in_valid_set` (A–F), `test_scholarship_in_valid_set` ({0, 50, 70, 100}) |
| Алдааны гэрээ | `test_letter_grade_out_of_range_raises`, `test_gpa_empty_raises`, `test_gpa_with_invalid_score_raises`, `test_scholarship_bad_gpa_raises`, `test_scholarship_negative_credits_raises`, `total_score`-ийн **талбар бүрд** тусдаа 5 шинж (`test_total_score_{att,lab,quiz1,quiz2,exam}_out_of_range_raises`) + `test_total_score_lab_below_range_raises` |
| Монотон | `test_letter_grade_monotonic`, `test_scholarship_monotonic` (gpa ба кредит өсөхөд тэтгэлэг буурахгүй) |
| Муж / инвариант | `test_gpa_in_range` (0–4), `test_scholarship_violation_gives_zero`, `test_total_score_in_range_and_is_sum` (0–100, нийлбэртэй тэнцүү) |
| Метаморф | `test_gpa_metamorphic_permute_and_duplicate` (дараалал солих, давхардуулах), `test_total_score_metamorphic_add_points` (нэг талбарт d нэмэхэд нийлбэр d-ээр өснө) |

**`total_score`-ийн алдааны гэрээ:** талбар бүрийн хувьд НЭГ талбарыг спекийн мужаас гадуур — доод талд
(`-10⁶ … lo`) БА дээд талд (`hi … 10⁶`), бүхэл ба бутархай тоогоор — үүсгэж, бусад дөрвөн талбарыг
хүчинтэй мужид нь үүсгэсэн (`outside()` ба `_others()` туслах функцүүд). Ингэснээр «бусад нь хүчинтэй»
тохиолдол үргэлж хангагдаж, алдаа зөвхөн шалгаж буй талбараас л гарах боломжтой болно.

### Унасан гаралт ба сөрөг жишээ

```bash
pytest tests_hypothesis 2>&1 | tee results/hypothesis-bug.txt   # .hypothesis/-гүй цэвэр ажиллуулалт
```

Үр дүн: **1 failed, 18 passed** (`results/hypothesis-bug.txt`). Hypothesis-ийн хумисан (shrink хийсэн) сөрөг жишээ:

```
E       Failed: DID NOT RAISE <class 'ValueError'>
E       Failing test case: test_total_score_lab_out_of_range_raises(
E           bad=41,
E           others={'att': 0,
E               'quiz1': 0,
E               'quiz2': 0,
E               'exam': 0},  # or any other generated value
E       )
```

Өөрөөр хэлбэл `total_score(att=0, lab=41, quiz1=0, quiz2=0, exam=0)` нь ValueError өгөхгүй, 41 буцаана.

**Спецификацитай харьцуулалт:** спек «лаб 0-40; гадуур бол ValueError» гэж заасан, тэгвэл 41 нь хүчингүй.
Код харин `if lab < 0 or lab > 50:` гэж **50**-ийг дээд хил болгосон (алдааны мессеж нь «Лаб 0-40» гэж зөв
бичигдсэн хэвээр). Иймд 40 < lab ≤ 50 утгууд хүлээн авагдана. Үр дагавар нь спекийн хоёр дахь заалт ч мөн
зөрчигдөнө: `total_score(10, 50, 10, 10, 30) = 110` буюу «буцаах утга ҮРГЭЛЖ 0-100» гэдэг баталгаа эвдэрнэ.
Hypothesis-ийн «Explanation» хэсэг ч алдаатай тохиолдолд л ажилласан мөрийг `calc.py:64` (`if quiz1 < 0 ...` —
өөрөөр хэлбэл lab-ийн шалгалтыг ValueError-гүй давсан) гэж зааж байна.

Илрүүлэлтийн тогтвортой байдал: `.hypothesis/`-ийг устгаад 10 удаа дахин ажиллуулахад (`results/hypothesis-repeat10.txt`) 10-уулаа энэ алдааг
олсон. Шалтгаан нь стратеги: `outside(0, 40)` нь хилийн яг гаднах утгуудыг (41, 40.000…01) Hypothesis
байнга сонгодог, бусад талбарууд үргэлж хүчинтэй. Багшийн хэмжилттэй харьцуулбал — бүх талбарыг нэгэн зэрэг
өргөн мужаас үүсгэвэл «бусад нь хүчинтэй» тохиолдол ховор болдог тул алдаа ховор олддог байсан.

### Сөрөг жишээг тогтоох (`@example` + `xfail`)

Олдсон жишээ зөвхөн `.hypothesis/` (gitignore-д) хавтсанд хадгалагддаг тул шинэ clone дээр санамсаргүй
үүсгэлт түүнийг дахин олохгүй байж болно. Иймд тестэд шууд бичиж тогтоосон, `calc.py`-г засаагүй:

```python
@pytest.mark.xfail(
    strict=True,
    reason="calc.py алдаа: lab-ийн дээд хил 50 (спек: 0-40) — total_score(0, 41, 0, 0, 0) ValueError өгөхгүй",
)
@given(bad=outside(*LIMITS["lab"]), others=_others("lab"))
@example(bad=41, others={"att": 0, "quiz1": 0, "quiz2": 0, "exam": 0})  # results/hypothesis-bug.txt-ийн сөрөг жишээ
def test_total_score_lab_out_of_range_raises(bad, others):
    _assert_field_rejected("lab", bad, others)
```

`@example` нь санамсаргүй үүсгэлтээс өмнө үргэлж ажилладаг тул тест `.hypothesis/`-гүй ч гэсэн тогтвортой
унана (xfailed). `strict=True` нь алдаа засагдвал (XPASS) тестийг улаан болгож, xfail-ийг арилгахыг сануулна.

**Ажиглалт — xfail нь гэрээний ажиллаж буй хэсгийг далдалдаг.** Эхний хамралтын хэмжилтэд мөр 63
(`raise ValueError("Лаб 0-40 хооронд")`) хамрагдаагүй гарсан: `@example(bad=41)` эхэлж ажиллаад шууд унасан
тул Hypothesis тухайн тестийн бусад (жишээ нь сөрөг) lab утгуудыг огт ажиллуулаагүй. Өөрөөр хэлбэл xfail
тавьсны дараа lab-ийн доод хилийн шалгалт эвдэрсэн ч ямар ч тест анзаарахгүй болж байсан. Иймд кодын
спекийг **хангаж буй** доод талыг тусад нь хамгаалах `test_total_score_lab_below_range_raises` (lab < 0 →
ValueError, ногоон) шинжийг нэмсэн.

```bash
pytest tests_hypothesis --cov=calc --cov-branch --cov-report=term-missing \
       --cov-report=json:results/cov-hypothesis.json 2>&1 | tee results/pytest-hypothesis.txt
python covpct.py results/cov-hypothesis.json
```

Үр дүн (`results/pytest-hypothesis.txt`): **19 passed, 1 xfailed** — xfail-ээс бусад нь ногоон.

```
results/cov-hypothesis.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
```

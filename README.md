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

---

## Хэсэг C: LLM — хоёр AI-гийн уралдаан

| | AI | Загвар | Prompt | Тест |
|---|---|---|---|---|
| AI 1 | Claude (Anthropic) | Claude Opus 5.5 (`claude-opus-5-5`), Claude Code-ийн контекстгүй шинэ sub-agent | `prompts/ai1.md` | `tests_ai1/test_calc.py` |
| AI 2 | ChatGPT (OpenAI) | TODO-MODEL, chatgpt.com | `prompts/ai2.md` | `tests_ai2/test_calc.py` |

Хоёуланд нь **ижил** prompt өгсөн: лабын жишээ prompt + `calc.py`-гийн бүтэн агуулга (спецификацитай docstring).
AI-гийн гаралтыг өөрчлөлгүй хадгалж ажиллуулаад, оюутны засвар бүрийг кодонд `[Оюутны засвар]` гэж тэмдэглэсэн.

### Ажиллуулалт

| Алхам | AI 1 (Claude) | AI 2 (ChatGPT) |
|---|---|---|
| AI-гийн анхны гаралт, өөрчлөөгүй | 7 failed, 168 passed (`results/pytest-ai1-before.txt`) | `ModuleNotFoundError: No module named 'lab13'` — 0 тест (`results/pytest-ai2-raw.txt`) |
| Import засварын дараа (давталтын өмнө) | — | 1 failed, 59 passed (`results/pytest-ai2-before.txt`) |
| Давталтын дараа, xfail тэмдэглэсэн | 511 passed, 17 xfailed (`results/pytest-ai1-after.txt`) | 149 passed, 2 xfailed (`results/pytest-ai2-after.txt`) |

### Засварын бүртгэл (улаан тест бүр спецификацитай тулгасан)

| AI | Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
|---|---|---|---|---|
| AI 1 | `test_total_score_out_of_range_raises[0-40.01-0-0-0]`, `[0-41-…]`, `[0-45-…]`, `[0-50-…]` (4) | `Failed: DID NOT RAISE <class 'ValueError'>` | **Код** (`calc.py:62` `lab > 50`, спек 0–40) | `pytest.param(..., marks=xfail(strict=True))` |
| AI 1 | `test_total_score_lab_upper_bound_is_40` | `DID NOT RAISE` — `total_score(0, 41, 0, 0, 0)` | **Код** | `@xfail(strict=True)` |
| AI 1 | `test_total_score_result_always_between_0_and_100[30-10-10-41-10]`, `[30-10-10-50-10]` (2) | `assert 101 <= 100`, `assert 110 <= 100` | **Код** (lab>40 хүлээн авснаас нийлбэр 100-аас хэтэрсэн) | Олон parametrize-ийн хослолоос зөвхөн lab>40 ба нийлбэр>100 үед `request.applymarker(xfail(strict=True))` |
| AI 1 (давталт) | `test_total_score_each_field_just_above_upper_raises[lab-0-40]` | `DID NOT RAISE` — lab=40.01 | **Код** | `name == "lab"` үед `request.applymarker(xfail)` |
| AI 1 (давталт) | `test_total_score_each_field_above_upper_with_others_max_raises[lab-0-40]` | `DID NOT RAISE` — lab=41, бусад нь дээд хилдээ | **Код** | `name == "lab"` үед `request.applymarker(xfail)` |
| AI 1 (давталт) | `test_total_score_lab_between_40_and_50_raises[40.5, 42, 45, 49.99, 50]` (5) | `DID NOT RAISE` | **Код** | `@xfail(strict=True)` |
| AI 1 (давталт) | `test_total_score_never_exceeds_100_with_max_others[40.01, 45, 50]` (3) | `assert result <= 100` (100.01, 105, 110) | **Код** | `@xfail(strict=True)` |
| AI 2 | Бүх файл (`from lab13 import ...`) | `ModuleNotFoundError: No module named 'lab13'` | **AI** (модулийн нэрийг таамагласан) | Import мөрийг `from calc import ...` болгож **зассан** |
| AI 2 | `test_total_score_lab_maximum_is_40` | `DID NOT RAISE` — `total_score(10, 41, 10, 10, 30)` | **Код** | `@xfail(strict=True)` |
| AI 2 (давталт) | `test_total_score_fractional_invalid_inputs[5-40.001-5-5-15]` | `DID NOT RAISE` | **Код** | `pytest.param(..., marks=xfail(strict=True))` |

Алдааг барьсан тестийг нэг ч устгаагүй. Спекийн хүлээлтийг буруу бичсэн (hallucination) тест аль ч AI-д
гараагүй — улаан тест бүр нэг л шалтгаантай: `calc.py:62` дээрх lab-ийн дээд хил 50.

**Ажиглалт:**
- AI 2-ийн давталтад нэмсэн `test_*_invalid_types` тестүүд (`str`/`None` → `TypeError`) нь спецификацид
  **заагаагүй** зан төлөвийг шалгаж байгаа — ногоон гарсан ч эдгээр нь Pynguin-ийнх шиг кодын одоогийн зан
  төлөвийг тогтоосон тест. AI өөрөө ч үүнийг анхааруулсан.
- AI 2-ийн тайлбар «lab=50 үед нийлбэр 110» гэж зөв хэлсэн ч тийм тест кодод бичээгүй — AI-гийн тайлбар ба
  бодит кодыг тулгаж шалгах шаардлагатайг харуулав.

### Хамралтаар давтах (iteration)

```
results/cov-ai1-before.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
results/cov-ai1-after.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
results/cov-ai2-before.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
results/cov-ai2-after.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
```

Хоёр AI-гийн анхны багц аль хэдийн 100% мөр, салааны хамралттай байсан тул term-missing-ийн «Missing» багана
хоосон, хамралтаар нэмэх зүйл үлдээгүй. Иймд давталтын prompt-д тайланг өгөөд «хамралт зөвхөн мөр ажилласныг
харуулна — спекийн дагуу шалгагдаагүй зааг, алдааны замыг нэм» гэж хүссэн. Хамралт өөрчлөгдөөгүй (100% → 100%)
ч AI 1 353 тест (10 нь алдааг дахин барьсан), AI 2 91 тест (1 нь алдааг барьсан) нэмсэн. Хамралтын хэмжүүр
энд «хангалттай» гэж дохио өгсөн ч спекийн зааг утгууд (40.001, 40.5 …) дутуу байсан нь хамралт ба алдаа
олдоц хоёрын ялгааг дахин харуулав.

### Аль нэг AI нуугдсан алдааг олсон уу?

**Тийм, хоёулаа олсон** — анхны хариултдаа л: AI 1 нь `lab` = 40.01/41/45/50 утгуудыг хүчингүй гэж шалгасан
4 тест + `test_total_score_lab_upper_bound_is_40`, AI 2 нь `test_total_score_lab_maximum_is_40`. Энэ нь
**спецификацийг өгсөн** учраас л боломжтой болсон: AI нь docstring-ийн «лаб 0-40» заалтаас хүлээгдэх утгыг
(хил 40) гаргаж, кодоос үл хамааран тест бичсэн — өөрөөр хэлбэл спек нь oracle болж ажилласан. Спекгүйгээр
зөвхөн кодыг өгсөн бол AI кодын `lab > 50`-ийг л «зөв» гэж үзэж 50-ийг хил гэж тестлэх байсан (Pynguin-ий
regression assertion-тэй адил). Мөн AI 2 тайлбартаа алдааг шууд нэрлэсэн нь AI кодыг уншиж спектэй
харьцуулдаг давуу талыг харуулна.

---

## Нэмэлт даалгавар — Сонголт 1: mutmut (mutation шүүлтүүр)

`pyproject.toml`-ын `[tool.mutmut]` хэсгийн `pytest_add_cli_args_test_selection` мөрөнд багц бүрийг ээлжлэн
(`["tests_pynguin/"]`, `["tests_hypothesis/"]`, `["tests_ai1/"]`, `["tests_ai2/"]`) бичиж, `mutants/`-ийг устгаад
`mutmut run`, дараа нь `mutmut results --all true` ажиллуулсан (mutmut 3.10.0). Гаралт: `results/mutmut-<багц>.txt`.
Ажиллуулсны дараа тохиргоог анхны утга (`["tests_hypothesis/"]`) руу нь буцаасан. Бүх багц эх код дээр ногоон
(xfail-тэй). `calc.py`-аас **107 мутант** үүссэн.

| Багц | Line % | Branch % | Алагдсан | Амьд | Mutation score | Мессежийн мутантыг хассан score |
|---|---|---|---|---|---|---|
| Pynguin | 97.4 | 96.7 | 48 | 59 | 44.9% (48/107) | 58.5% (48/82) |
| Hypothesis | 100.0 | 100.0 | 58 | 49 | 54.2% (58/107) | 70.7% (58/82) |
| AI 1 (Claude) | 100.0 | 100.0 | **82** | 25 | **76.6%** (82/107) | **100%** (82/82) |
| AI 2 (ChatGPT) | 100.0 | 100.0 | 78 | 29 | 72.9% (78/107) | 95.1% (78/82) |

(Хамралт нь `results/cov-pynguin.json`, `cov-hypothesis.json`, `cov-ai1-after.json`, `cov-ai2-after.json`-оос.)

**Амьд үлдсэн мутантуудын шинжилгээ** (`results/mutmut-survivors.txt` — мутант бүрийн өөрчлөгдсөн мөр):

- **25 мутант 4 багцад бүгдэд нь амьд** — бүгд `ValueError`-ийн **мессежийг** өөрчилсөн (`ValueError(None)`,
  `"XX…XX"`, жижиг/том үсэг). Аль ч багц `pytest.raises(ValueError)`-ээр зөвхөн төрлийг шалгаж, мессежийг
  шалгадаггүй тул эдгээр нь тестүүдийн хувьд «тэнцүү» (equivalent) мутантууд. Иймд сүүлийн баганад тэдгээрийг
  хасаж 82 «зан төлөвийн» мутант дээр тооцов.
- **AI 1** зан төлөвийн 82 мутантыг бүгдийг алсан — зааг утга бүрийг (89.99/90, 3.79/3.8, 14/15 кредит …) яг
  хүлээгдэх утгатай нь шалгасан тул `>=` → `>`, `90` → `91` зэрэг мутантууд бүгд баригдсан.
- **AI 2** 4 мутант үлдээсэн: `scholarship`-ийн `gpa_val < 0` → `<= 0` / `< 1` (gpa 0–1 хоорондох хүчинтэй утгыг
  нэг ч тест ашиглаагүй), `total_score`-ийн `lab > 50` → `>= 50` / `> 51` (lab = 50-ийн тест байхгүй).
- **Hypothesis** 24 зан төлөвийн мутант үлдээсэн: `letter_grade`-ийн бүх зааг (`>= 90` → `> 90`, `>= 91` …),
  `scholarship`-ийн босго ба `and` → `or`. Шалтгаан нь миний шинж чанарууд **харьцааны** (гаралт олонлогт
  багтана, монотон, муж) — «90 оноо яг A» гэх мэт тодорхой утгыг заагаагүй тул босгыг 1-ээр шилжүүлсэн код ч
  эдгээр шинжийг хангасаар байна. Мөн санамсаргүй үүсгэлт яг хилийн утгыг (`exam = 30`) заавал сонгодоггүй.
- **Pynguin** хамгийн олон (34) зан төлөвийн мутант үлдээсэн: `letter_grade`-ийг бараг шууд шалгаагүй (зөвхөн
  -2237 болон `gpa`-аар дамжуулан), assertion-ууд нь цөөн тохиолдлын одоогийн утгыг л тэмдэглэдэг.
- Сонирхолтой нь `lab > 50` → `>= 50` мутантыг зөвхөн AI 1 алсан: мутант lab = 50-ийг хүчингүй болгосноор
  `xfail(strict=True)` тест санаандгүй «зөв» болж (XPASS) улаан болсон — strict xfail нь алдааны засвар, хэсэгчилсэн
  засварыг ч мэдэрдэг.

**Хамралтын хүснэгттэй зөрж байна уу? — Тийм.** Hypothesis, AI 1, AI 2 гурвын хамралт ижилхэн 100%/100% боловч
mutation score нь 54.2%-иас 76.6% хүртэл ялгаатай; хамгийн өндөр хамралттай багцуудын нэг (Hypothesis) mutation
score-оор хоёрдугаарт сул. Хамралт нь мөр **ажилласан** эсэхийг, mutation score нь тестийн **assertion код дахь
өөрчлөлтийг илрүүлж чадах** эсэхийг хэмждэг — тестийн чанарын хувьд mutation score илүү бодит шүүлтүүр.

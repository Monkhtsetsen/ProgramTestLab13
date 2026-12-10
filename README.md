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

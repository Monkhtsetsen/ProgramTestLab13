# AI 2 — ChatGPT

- **AI:** ChatGPT (OpenAI), chatgpt.com
- **Загвар:** GPT-6 (chatgpt.com, үнэгүй хувилбар — интерфейс дээр «This chat uses GPT-6» гэж заасан)
- **Хэрхэн ажиллуулсан:** chatgpt.com дээр шинэ чат нээж, доорх prompt-уудыг дарааллаар нь оруулсан. AI 1-тэй ижил prompt.
- **Огноо:** 2026-12-10
- **Үр дүн:** `tests_ai2/test_calc.py` (AI-гийн анхны хариулт + давталтын нэмэлт тестүүд; оюутны засвар
  `[Оюутны засвар]` гэж тэмдэглэсэн)

## Prompt 1 — тест бичүүлэх

````
Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий.

```python
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam
```
````

**AI-гийн хариултын тэмдэглэл:** тестүүдийг `test_lab13.py` нэртэй файлд, `from lab13 import ...` гэж import хийхээр
бичсэн (модулийн нэрийг таамагласан). Тайлбар хэсэгтээ алдааг шууд нэрлэсэн: «Лабын дээд хязгаар 40 биш 50»,
«`total_score(10, 50, 10, 10, 30)` үр дүн нь 110 болно» — гэвч lab=50-аар 0–100-г шалгах тест кодод байхгүй.

## Prompt 2 — хамралтаар давтах (iteration), нэг чатад үргэлжлүүлж

````
Таны тестүүдийн хамралтын тайлан (pytest --cov=calc --cov-branch --cov-report=term-missing):

Name      Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------
calc.py      39      0     30      0   100%

Missing багана хоосон — мөр ба салааны хамралт 100%. Гэхдээ хамралт нь зөвхөн мөр ажилласныг харуулна. Спецификацийн дагуу одоогийн тестүүд шалгаагүй үлдсэн зааг утга, алдааны зам, төрлийн тохиолдлуудыг (жишээ нь бутархай зааг, талбар бүрийн доод/дээд хил, хослол) олж нэмэлт pytest тест бич. Зөвхөн файлын төгсгөлд залгах нэмэлт тест функцүүдээ (import мөргүй) кодоор өг.
````

**AI-гийн хариултын тэмдэглэл:** бутархай зааг, тэтгэлгийн gpa/кредитийн яг зааг, талбар бүрийн min/max, бутархай
хүчингүй утга, мөн `str`/`None` төрлийн оролтод `TypeError` шалгах тестүүд нэмсэн. Өөрөө «төрлийн тестүүд нь
спецификацид тусгайлан заагаагүй Python-ийн TypeError зан төлөвийг шалгаж байгаа» гэж анхааруулсан.

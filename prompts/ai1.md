# AI 1 — Claude

- **AI:** Claude (Anthropic)
- **Загвар:** Claude Opus 5.5 (`claude-opus-5-5`)
- **Хэрхэн ажиллуулсан:** Claude Code-ийн тусдаа шинэ sub-agent (өмнөх ярианы контекстгүй). Зөвхөн доорх prompt-ыг
  авсан: репог, README-г, Hypothesis-ийн үр дүнг ХАРААГҮЙ, ямар ч хэрэгсэл (файл унших, код ажиллуулах) ашиглаагүй.
- **Огноо:** 2026-12-10
- **Үр дүн:** `tests_ai1/test_calc.py` (AI-гийн анхны хариулт + давталтын нэмэлт тестүүд; оюутны засвар
  `[Оюутны засвар]` гэж тэмдэглэсэн)

## Prompt 1 — тест бичүүлэх

Эхний мөр нь sub-agent-д зөвхөн хариултын хэлбэрийг заасан (хэрэгсэл ашиглахгүй, зөвхөн файлын агуулга буцаах).

````
Do not use any tools and do not read any files — answer only from the text below. Reply with ONLY the complete contents of a single Python test file named test_calc.py (it does `import calc`), no explanation before or after.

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

## Prompt 2 — хамралтаар давтах (iteration)

````
Do not use any tools and do not read any files. Reply with ONLY Python code: additional test functions to append to the end of your test_calc.py (pytest and calc are already imported; no import lines, no explanation).

Таны тестүүдийн хамралтын тайлан (pytest --cov=calc --cov-branch --cov-report=term-missing):

Name      Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------
calc.py      39      0     30      0   100%

Missing багана хоосон — мөр ба салааны хамралт 100%. Гэхдээ хамралт нь зөвхөн мөр ажилласныг харуулна. Спецификацийн дагуу одоогийн тестүүд шалгаагүй үлдсэн зааг утга, алдааны зам, төрлийн тохиолдлуудыг (жишээ нь бутархай зааг, талбар бүрийн доод/дээд хил, хослол) олж нэмэлт pytest тест бич.
````

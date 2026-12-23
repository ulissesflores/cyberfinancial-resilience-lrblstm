<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# איך לתרום

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · **עברית**

תודה על ההתעניינות. זהו מאגר מחקר, ולכן כמה כללים שונים מאלה של פרויקט רגיל.

## הכנה

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.lock.txt   # the full environment; requirements.txt has only the 7 top-level pins
pip install ruff interrogate   # only for the lint step of the gate
```

## שער האיכות

כל שינוי חייב לעבור בהצלחה את כל הבדיקות הבאות (אלו הבדיקות שמערכת ה־CI מריצה):

```bash
python -m pytest -q && \
ruff format --check scripts && ruff check scripts && \
interrogate -vv -f 100 scripts && \
python -m compileall scripts
```

## כללים

1. **הוסיפו או עדכנו בדיקה לכל התנהגות שאתם משנים.** שינוי בלי בדיקה שנכשלת לפניו ועוברת אחריו אינו מוכן.
2. **לעולם אל תערכו קובץ קפוא.** קפואים: `runs/<RUN_ID>/`, `the published release v0.1.1`. תיקון נכנס בגרסה חדשה או בהרצה חדשה, לעולם לא במקום.
3. **אין מידע פרטי.** אין נתיבים אישיים, אסימונים (tokens) או כתובות דוא"ל פרטיות; החריג היחיד הוא המטא-נתונים הציבוריים של המחבר.

## מה מתקבל בברכה

אפשר לפתוח issue ציבורי בנוגע לפקודה מהתיעוד שנכשלת, לבדיקת שלמות שנכשלת בעותק שלא שונה, למספר שפורסם ואינו תואם לפלט שלו, לבעיית תלויות או למחלוקת מדעית או עריכתית.

## Pull requests

תארו במספר שורות מה השתנה ומדוע. שמרו על commits קטנים; הודעות ה-commit באנגלית, בציווי, עם כותרת של 50 תווים לכל היותר. שינויים מגיעים ל-`main` רק דרך pull request שעובר את בדיקות ה-CI.

עצם הגשת התרומה מהווה הסכמה לכך שהקוד יופץ ברישיון Apache-2.0 והטקסט והנתונים ברישיון CC-BY-4.0, כמפורט ב־`NOTICE`.

## אבטחה

דווחו על פגיעויות באופן פרטי; ראו `SECURITY.md`.

ההשתתפות כפופה ל[קוד ההתנהגות](../../CODE_OF_CONDUCT.md).

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img alt="cyberfinancial-resilience-lrblstm: בנתונים מדומים, ‏LR-BLSTM המלא (D) משתווה ל-LSTM הרגיל במדד החוסן; ההשערה אינה מאושרת." src="assets/brand/banner-he-light.svg" width="100%">
</picture>

<div dir="rtl">

**חוק תורים (חוק ליטל), רשת LSTM בייסיאנית ובקר, שנבדקו על סימולטור: ה-LR-BLSTM המלא אינו יוצא בראש, והמאגר אינו מכיל שום תוצאה על נתוני שוק.**

</div>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.18275035-0f766e)](https://doi.org/10.5281/zenodo.18275035)
![קוד: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-0f766e)
![טקסט ואיורים: CC BY 4.0](https://img.shields.io/badge/text-CC--BY--4.0-0f766e)
![Python 3.12](https://img.shields.io/badge/python-3.12-0f766e)
![בדיקות: ‎13](https://img.shields.io/badge/tests-13_passing-0f766e)
![נתוני האבלציה: מדומים](https://img.shields.io/badge/ablation%20data-simulated-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18558/badge)](https://www.bestpractices.dev/projects/18558)

</div>

<div dir="rtl">

> [!IMPORTANT]
> **ממצא.** בסימולטור של המאגר הזה, עם זרע אחד, ה-LR-BLSTM המלא (D) מקבל את אותו מדד חוסן כמו ה-LSTM הרגיל (A):
> **‎0.6935**. הווריאנט שיש לו רק את עונש ליטל (C) מקבל ‎0.6938. ההשערה הכתובה בקוד, של-D הפגיעה הנמוכה ביותר והמדד
> הגבוה ביותר, **אינה מאושרת**. המדד סופר את העבודה שסופקה, לא את החוסן: תור שקצבו לעולם אינו מוגבל מקבל **‎0.8990**,
> מעל כל ארבעת המודלים.

</div>

<div dir="rtl">

> [!WARNING]
> **נתונים מדומים, זרע אחד, הרצה אחת.** האבלציה רצה על סימולטור, לא על נתוני בורסה. שלב 1
> (ממשק REST ציבורי של Binance, BTC/USDT) נפרד: הפלטים שלו אינם מנוהלים בגרסאות (`runs/` מתעלמים ממנו), ולכן
> המאגר אינו מכיל שום תוצאה על נתוני שוק. הבדלים בספרה הרביעית אחרי הנקודה במדד אינם ניתנים להבחנה מרעש
> עם זרע אחד, ושום דבר כאן אינו אומר משהו על שווקים אמיתיים.

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img alt="‎0.0004 הפער במדד החוסן בין C לשלושת האחרים, ששווים ביניהם; ‎76,136x יחס השגיאות הריבועיות של D, הלם/שקט: הנמוך ביותר, בגלל השגיאה הגבוהה בשקט; 4/4 מודלים עם 0 צעדי התאוששות: הקריטריון מתקיים תמיד מעצם הבנייה; ‎0.471 שגיאת כיול (ECE) של D תחת הלם; ב-LSTM הרגיל (A): ‎0.288" src="assets/brand/cards-he-light.svg" width="100%">
</picture>

<div dir="rtl">

דף המחקר המצוטט ב-[`CITATION.cff`](CITATION.cff) הוא בפורטוגזית (הדפים בשפות האחרות נושאים כותרת מתורגמת מעל הטקסט בפורטוגזית):
<https://ulissesflores.com/research/2025-little-law-resilience>. הוא עוסק בחוק ליטל לצורך יכולת חיזוי של אספקה בפעולות
מדעי נתונים; הוא אינו מדווח על האבלציה הזו או על איסוף נתוני השוק.

המאגר הזה הוא תוכנת מחקר בשלושה חלקים: צינור של **שלב 1** שאוסף נתוני שוק ציבוריים (OHLCV ועסקאות) ומצייר איורים
חקרניים בתיקיות הרצה עם סכומי ביקורת; סימולטור של **שלב 2**, ארבעה וריאנטים של מודל LSTM (A עד D), בקר
הגבלת קצב והמדדים שמשווים ביניהם, שרצים בפקודה אחת; והתוצאה המוקפאת של ההרצה הזו, שהתמונות וחמשת קובצי ה-README
מדפיסים. לא מומש שום ניתוח של התפשטות לחץ.

## מה המאגר תורם

1. **אבלציה הניתנת להפרכה, עם התשובה שלה על הרשומה.** ארבעה מודלים שנבדלים בשני מתגים (היסק "בייסיאני" באמצעות MC-dropout
   ועונש של חוק ליטל בפונקציית ההפסד) מאומנים על המשטר השקט ומוערכים על זנב עם הלמים, ומדורגים לפי יחס שגיאה ריבועית, שגיאת כיול
   ומדד חוסן
   שמחושב בהרצה חוזרת של התור. ההרצה מוקפאת ב-[`results/ablation-seed42.json`](results/ablation-seed42.json) והקובץ
   `train_lr_blstm.py` מדפיס `Thesis confirmed: False`.
2. **מדדים שאפשר לבקר, ושניים שאינם מבחינים.** קריטריון זמן ההתאוששות מתקיים בכל צעד מעצם הבנייה (זמן השהייה מוגדר כ-L / lambda), ולכן המדד מצטמצם לתפוקה שנשמרת. לומר זאת הוא חלק מהתוצאה.
3. **חוזה הרצה.** בכל תיקיית הרצה יש `manifest.json`; האיסוף, הניתוח החקרני והאבלציה כותבים לצדו `checksums.sha256` (SHA-256). הבדיקות בודקות את הדטרמיניזם של הסימולטור ואת
   סכומי הביקורת של הרצת אבלציה.

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img alt="שגיאה ריבועית תחת הלם ביחס למשטר השקט, לפי מודל: A  ‏LSTM רגיל ‎152,021; B  ‏בייסיאני (MC-dropout) ‎93,441; C  ‏עונש ליטל ‎149,850; D  ‏בייסיאני + עונש ליטל ‎76,136. היחס הנמוך ביותר (D) נובע מהשגיאה הגבוהה ביותר בקטע השקט: ‎259.7, לעומת ‎120.4 ב-A. תחת הלם השגיאה הנמוכה ביותר היא של A: ‎18,298,804, לעומת ‎19,771,478 ב-D." src="assets/brand/chart-he-light.svg" width="100%">
</picture>

<div dir="rtl">

## הדגמת הפעולה

</div>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="הקלטת מסוף: בדיקות ה-README ובדיקות המאגר רצות ועוברות, עם המפרש של סביבת הפרויקט" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

<div dir="rtl">

## במבט אחד

| | |
|---|---|
| שאלה | האם LSTM בייסיאני שמוסדר בחוק ליטל שומר על תור עמיד יותר תחת הלם מאשר ה-LSTM הרגיל? |
| שלב 1 (קוד) | ממשק REST ציבורי של Binance, BTC/USDT, נרות OHLCV של דקה אחת ל-‎90 ימים ורק עם `--with_trades` גם עסקאות של עד ‎14 ימים (`--max_trades`, ברירת מחדל: ‎200,000), נאספים לפי דרישה אל `runs/<RUN_ID>/` |
| שלב 2 (תוצאה מוקפאת) | סימולטור של ‎6,000 צעדים, ארבעה מודלים (A עד D), ‎12 עידנים, חלון של ‎48 צעדים, ‎30 דגימות dropout בהיסק, משקל עונש ליטל ‎0.5, זרע ‎42 |
| נתוני שוק במאגר | אין |
| בדיקות | ‎13 (`pytest -q tests`), וכן בדיקות ה-README ב-`tests_readme/` |
| סביבה | Python 3.12 (נבדק) לסביבה המלאה, `requirements.lock.txt` (torch 2.16.0, NumPy 2.1.3) |

## התחלה מהירה

</div>

```bash
git clone https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm.git
cd cyberfinancial-resilience-lrblstm
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.lock.txt
.venv/bin/python scripts/train_lr_blstm.py          # the ablation, 3 to 4 minutes on a laptop CPU
```

<div dir="rtl">

הפלט הצפוי (מזהה ההרצה הוא שעת ה-UTC שלה):

</div>

```text
[OK] Ablation run: runs/<RUN_ID>
[OK] Winner by Resilience Index: C
[OK] Thesis confirmed: False
```

<div dir="rtl">

השוו לתוצאה המוקפאת והריצו את הבדיקות:

</div>

```bash
RUN_ID="paste-the-run-id"   # the identifier printed by the trainer
diff "runs/$RUN_ID/results.json" results/ablation-seed42.json   # lists the squared-error numbers that move (see below)
.venv/bin/python -m pytest -q tests                     # ‎13 tests
.venv/bin/python -I -m unittest discover -s tests_readme   # the README numbers
```

<div dir="rtl">

הקובץ המוקפא הופק עם Python 3.12, torch 2.12.0 ו-NumPy 2.1.3 על CPU (macOS, arm64), הסביבה של הנעילה בקומיט `ce198b1`; שתי הרצות נתנו את אותם בתים.
`requirements.lock.txt` נועל עכשיו את torch 2.16.0 (קומיט `96282cb`), ואיתו ההרצה אינה משחזרת את הקובץ המוקפא בית אחר בית: מדד החוסן, שגיאות הכיול
והמנצחים זהים, ורק השגיאות הריבועיות ויחסיהן משתנים, מהספרה המשמעותית השישית (נבדק ב-macOS, arm64). לכן ה-`diff` שלמעלה מציג את השורות האלה במקום לא להדפיס דבר;
בפלטפורמות אחרות צפו גם להבדל מהסוג הזה. איסוף שלב 1 דורש את הממשק החי של הבורסה ואינו חלק מההתחלה המהירה; ראו [`docs/en/reproducibility.md`](docs/en/reproducibility.md) (המסמכים באנגלית; קיימים גם בפורטוגזית ובספרדית).

## תוצאות

הרצה מוקפאת (זרע ‎42, ‎6,000 צעדים, ההלמים נמצאים בשליש האחרון של הסדרה). יחס שגיאה ריבועית = שגיאה ריבועית ממוצעת על הזנב עם ההלמים חלקי
אותה שגיאה על קטע שקט שנמצא בתוך חלונות האימון (לא הופרש). שתיהן נמדדות מול זמן השהייה הנצפה, הכולל רעש שהוסף בכוונה ב-‎500 מתוך
‎1,984 הצעדים הנמדדים בזנב עם ההלמים; ECE = שגיאת כיול צפויה תחת הלם (0 הוא מושלם); מדד החוסן הוא
התפוקה שנשמרת חלקי אחד ועוד זמן ההתאוששות ביחס לאופק ייחוס, וזמן ההתאוששות הוא 0 צעדים בכל ארבעת המודלים.

| מודל | בייסיאני (MC-dropout) | עונש ליטל | יחס שגיאה ריבועית | ECE תחת הלם | מדד חוסן |
|---|---|---|---:|---:|---:|
| A | לא | לא | ‎152,021 | ‎0.288 | ‎0.6935 |
| B | כן | לא | ‎93,441 | ‎0.490 | ‎0.6935 |
| C | לא | כן | ‎149,850 | ‎0.288 | ‎0.6938 |
| D | כן | כן | ‎76,136 | ‎0.471 | ‎0.6935 |

היחסים עצומים מסיבה שנמצאת בסימולטור, לא במודלים: במשטר השקט זמן השהייה המדומה מגיע לשיא של ‎36.18 צעדים,
ואילו בזנב עם ההלמים הוא עומד בממוצע על ‎4,136 צעדים והתור עדיין באורך ‎206,022 פריטים בצעד האחרון, כי פרץ של הגעות
משאיר צבר שקצב השירות אינו מצליח לרוקן לפני שהסדרה נגמרת. כל יחס תלוי גם בשגיאת האימון
של אותו מודל בקטע השקט, ולכן יחס נמוך יותר אינו תחזית טובה יותר. קראו את הטבלה כך: "‏A, B ו-D שווים במדד ו-C גבוה מהם ב-‎0.0004; ל-D היחס הנמוך ביותר; לשתי הזרועות הבייסיאניות ECE גבוה יותר", על
הסימולטור הזה ועם הזרע הזה.

בערכים מוחלטים ל-D השגיאה הגבוהה ביותר בקטע השקט (‎259.7, לעומת ‎120.4 ב-A), ולכן היחס שלו הוא הנמוך ביותר. על הזנב עם ההלמים השגיאה הנמוכה ביותר היא של A ‏(‎18,298,804, לעומת ‎19,771,478 ב-D).

## מגבלות ידועות של הניסוי

כל נקודה נבדקה בהרצת הקוד של המאגר הזה; הסקריפטים לא נערכו כאן.

1. **הקטע השקט במכנה אינו מופרש.** חלונות האימון הם ‎[0, ‎3,571) והקטע השקט הוא ‎[‎2,678, ‎3,571) (`calm_eval` ו-`train_end` ב-`scripts/train_lr_blstm.py`): ‎893 חלונות משמשים גם לאימון וגם למדידה, ולכן כל יחס מחלק שגיאת הלם בשגיאת אימון.
2. **הנרמול רואה את ההלמים.** הממוצעים וסטיות התקן של המשתנים ושל המטרה מחושבים על הסדרה כולה, כולל הזנב עם ההלמים, לפני החלוקה (`build_dataset` ב-`scripts/models.py`); סקאלת המטרה גדולה פי מאות מזו של החלק השקט.
3. **ל-A ול-C אי-ודאות שונה מזו של B ושל D.** הזרועות הלא-בייסיאניות מקבלות סטיית תקן חזויה קבועה, חצי מסטיית התקן של המטרה על הסדרה כולה; B ו-D משתמשים ב-MC-dropout. השוואת ה-ECE משווה שתי בניות, לא רק "בייסיאני או לא".
4. **הבקר הוא הרצה חוזרת, לא לולאת משוב.** ההגבלה מחושבת מתחזיות שנעשו לפני שהתור הוסמלץ מחדש; תחזיות הזנב עם ההלמים מתייחסות לצעדים ‎4,016 ואילך בעוד ההרצה החוזרת מתחילה בצעד ‎4,000, והתור המוּרץ מתחיל ריק.
5. **המדד אינו מבחין ומתגמל שירות.** באותה הרצה חוזרת מקדם הגבלה קבוע בערך המינימלי (0.2) נותן ‎0.6935, המדד של A, B ו-D; ללא הגבלת קצב לעולם מתקבל ‎0.8990, מעל כל המודלים. זו עבודה שסופקה ביחס לייחוס השקט, לא בריאות התור.
6. **בדיקת ההשערה רפויה מההשערה.** `thesis_confirmed` נכון כאשר ל-D המדד הטוב ביותר והפגיעה הנמוכה ביותר היא של C או של D ‏(`scripts/train_lr_blstm.py`); כאן הוא שגוי בכל מקרה.
7. **`--epochs` נרשם אך אינו מופעל.** האימון תמיד רץ בברירת המחדל של 12 עידנים; כאן ערך ברירת המחדל מתאים.
8. **אתחול אחד לכל זרוע.** זרע האימון של זרוע הוא זרע ההרצה ועוד קוד האות שלה, ולכן הרצה אחת אינה מפרידה בין שני המתגים לבין רעש האתחול.
9. **המטרה הנמדדת משובשת בכוונה.** השגיאות הריבועיות וה-ECE משווים את התחזיות לזמן השהייה הנצפה (`obs_W`). ההלם העוין מכפיל אותו ברעש אקראי ב-‎500 מתוך ‎1,984 הצעדים הנמדדים, ולכן המטרה כוללת רעש שהוזרק.

## מה נטען ומה לא

| נטען | לא נטען |
|---|---|
| המספרים של [`results/ablation-seed42.json`](results/ablation-seed42.json) הם אלה שהתמונות וחמשת קובצי ה-README מדפיסים; הבדיקות בודקות את טבלת התוצאות, את התמונות ואת ההתאמה בין חמשת הקבצים | שהם תקפים לזרע אחר, ללוח הלמים אחר או לשווקים אמיתיים: זרע אחד, הרצה אחת |
| הסימולטור מגדיר את זמן השהייה כ-`W = L / max(lambda, 1e-6)`, ולכן, עם פרמטרי ברירת המחדל, השארית שלו היא רק שגיאת נקודה צפה; הסימולטור דטרמיניסטי לזרע קבוע | שחוק ליטל מתקיים בשווקי קריפטו אמיתיים: משתני שלב 1 הם מדדים עקיפים, לא מדידות של תור |
| עם הסביבה של הנעילה בקומיט `ce198b1` (torch 2.12.0) ההרצה שיחזרה את הקובץ המוקפא בית אחר בית (שתי הרצות) | שוויון בית אחר בית עם הנעילה של היום (torch 2.16.0) או בפלטפורמות אחרות: עם torch 2.16.0 השגיאות הריבועיות ויחסיהן משתנים מהספרה המשמעותית השישית, עם אותם מנצחים |
| ההשערה הכתובה בקוד (ל-D הפגיעה הנמוכה ביותר והמדד הגבוה ביותר) אינה מאושרת בהרצה הזו | שהרעיון של LR-BLSTM נכשל: זה סימולטור קטן, עם תצורה אחת וקריטריון התאוששות ריק מעצם הבנייה |
| איסוף שלב 1 משתמש כברירת מחדל ב-BTC/USDT, נרות של דקה אחת, ‎90 ימים של OHLCV ורק עם `--with_trades` גם ‎14 ימים של עסקאות (המספרים הם ברירות המחדל של `collect_data.py`, וחוזרים ב-`configs/data.yaml`) | כל ממצא על השוק: שום הרצה של שלב 1 אינה מנוהלת כאן בגרסאות |

## שלמות הנתונים

אין חותם לכל המאגר. מה שקיים הוא חוזה ההרצה: כל תיקיית הרצה נושאת `manifest.json` וכאשר יש בה תוצרים גם `checksums.sha256`, והתוצאה
המוקפאת היא קובץ אחד עם ערך גיבוב רשום.

</div>

<div dir="rtl">

תיעוד המקור כאן הוא לפי הרצה, לא לפי מאגר: המניפסט רושם פרמטרים וסביבה, וסכומי הביקורת מכסים את הקבצים. בשלב 1 הריצו את `data_summary.py`
אחרי הניתוח החקרני ולפני הבדיקה: הניתוח כותב ליומן שלו אחרי שחישב את ערך הגיבוב שלו.

</div>

```bash
shasum -a 256 results/ablation-seed42.json    # e1da23bcec6cd9c45dec8675a42fa3edf1cac310c4891bac302bf8f30ee9f736
(cd "runs/$RUN_ID" && shasum -a 256 -c checksums.sha256)
```

<div dir="rtl">

ה-DOI מתייחס בארכיון לגרסה `v0.1.1` (31 קבצים: צינור שלב 1, ללא סימולטור, מודלים או בדיקות). הסימולטור, המודלים, הבקר
והאבלציה נוספו ל-`main` אחרי הגרסה הזו, ולכן ה-DOI אינו מכסה אותם; כדי לצטט אותם, צטטו את המאגר ב-commit שהרצתם.

## מבנה

</div>

```text
configs/       הגדרות ייחוס להרצה ולנתונים (הסקריפטים נושאים את אותן ברירות מחדל)
schema/        תיאור פורמלי של מערך הנתונים ושל המניפסט
scripts/       שלב 1: collect_data, eda_generate_figures, data_summary, make_run; שלב 2: simulate, models, controller, metrics, train_lr_blstm
results/       התוצאה המוקפאת של האבלציה (זרע 42)
tests/         ‎13 בדיקות: דטרמיניזם, המתמטיקה, חוזה ההרצה, האיורים
tests_readme/  איורי ה-README וחמשת ה-README נעולים לתוצאה המוקפאת
assets/        איורי ה-README שמצוירים בקוד (brand/) והקלטת המסוף (demo/)
docs/          en, pt-BR, es (שחזוריות, נימוק הנתונים, מודל איומים, כרטיס מודל); adr/; community/
```

<div dir="rtl">

## תרומה, אבטחה, רישיון

[CONTRIBUTING.md](CONTRIBUTING.md) &rlm;· [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) &rlm;· [SECURITY.md](SECURITY.md) (דווחו על פגיעויות אבטחה באופן
פרטי) · מדריכים מתורגמים ב-[`docs/community/`](docs/community/) · קוד ברישיון
[Apache-2.0](LICENSES/Apache-2.0.txt); טקסט ואיורים ברישיון [CC BY 4.0](LICENSES/CC-BY-4.0.txt); ראו את [`NOTICE`](NOTICE) לגבי סימן המעבדה ותנאי
נתוני השוק.

## מחבר

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![אתר](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[העמוד של מאגר זה](https://ulissesflores.com/he/repositorios/cyberfinancial-resilience-lrblstm)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

<div dir="rtl">

## ציטוט

</div>

```bibtex
@software{flores_cyberfinancial_resilience_lrblstm,
  author    = {Flores, Carlos Ulisses},
  title     = {Cyber-Financial Resilience via Little's Law and Bayesian LSTM (LR-BLSTM)},
  year      = {2026},
  version   = {0.1.1},
  doi       = {10.5281/zenodo.18275035},
  publisher = {Zenodo},
  url       = {https://doi.org/10.5281/zenodo.18275035}
}
```

<div dir="rtl">

ה-DOI שלמעלה הוא רשומת Zenodo של גרסה 0.1.1 (שלב 1 בלבד, ראו שלמות הנתונים); לקוד שלב 2 ב-`main` אין DOI משלו. מטא-נתונים לקריאת מכונה:
[`CITATION.cff`](CITATION.cff) ו-[`codemeta.json`](codemeta.json).

## מקורות מרכזיים

</div>

- Little, J. D. C. (1961). A proof for the queuing formula: L = λW. *Operations Research, 9*(3), 383-387. <https://doi.org/10.1287/opre.9.3.383>
- Hochreiter, S., & Schmidhuber, J. (1997). Long short-term memory. *Neural Computation, 9*(8), 1735-1780. <https://doi.org/10.1162/neco.1997.9.8.1735>
- Gal, Y., & Ghahramani, Z. (2016). Dropout as a Bayesian approximation: representing model uncertainty in deep learning. *Proceedings of the 33rd International Conference on Machine Learning, PMLR 48*, 1050-1059. <https://proceedings.mlr.press/v48/gal16.html>
- Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). On calibration of modern neural networks. *Proceedings of the 34th International Conference on Machine Learning, PMLR 70*, 1321-1330. <https://proceedings.mlr.press/v70/guo17a.html>
- Merton, R. C. (1976). Option pricing when underlying stock returns are discontinuous. *Journal of Financial Economics, 3*(1-2), 125-144. <https://doi.org/10.1016/0304-405X(76)90022-2>

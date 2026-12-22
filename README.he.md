<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img alt="ulissesflores-research: 6 מאגרים ציבוריים ו-4 DOI של Zenodo, כל אחד מהם נבדק מול המקור שלו ב-⁦2026-12-22⁩." src="assets/brand/banner-he-light.svg" width="100%">
</picture>

# Ulisses Flores Research

**היכן המחקר מתפרסם: 6 מאגרים ציבוריים ו-4 DOI של Zenodo, כל אחד נבדק מול המקור שלו ב-2026-12-22.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

![רישיון: CC BY 4.0](https://img.shields.io/badge/רישיון-CC--BY--4.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![DOI שנבדקו 4/4](https://img.shields.io/badge/DOI%20שנבדקו-4%2F4-0f766e)
![תמונת מצב 2026-12-22](https://img.shields.io/badge/תמונת%20מצב-2026--12--22-c2410c)

</div>

<div dir="rtl">

> [!IMPORTANT]
> **ממצא.** ב-**2026-12-22** האינדקס הזה מונה **6** מאגרים ציבוריים, **4** מהם עם DOI של Zenodo. כל אחד מ-**4** ה-DOI הפנה לרשומה ב-Zenodo שכותרתה היא זו שנרשמה ב-[`papers.json`](papers.json). הרשומות הן הפקדות תוכנה, לא מאמרים; ב-**3** מתוך 4 היוצר הוא מחבר האינדקס, והרשומה האחרת, מהדורה של התוכנה שעליה מבוסס הפרויקט, מציינת כיוצר את מחבר התוכנה המקורית. מספר תיקיות העבודה למאמרים במאגר: **1**; מספר המאגרים שהן מקשרות אליהם: **1**.

> [!WARNING]
> **תמונת מצב, לא עדכון שוטף.** שדות Zenodo ו-GitHub ב-`papers.json` נקראו ב-2026-12-22 ושום דבר כאן לא מעדכן אותם. לרשומות מתווספות גרסאות חדשות ומאגרים משנים שם: כדי לבדוק שוב את מזהי ה-DOI, הריצו `python3 -I scripts/check_index.py --online`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img alt="‎6 מאגרים ציבוריים המקושרים מהאינדקס, 5 מהם מודגשים ב-README; 4/4 DOI של Zenodo הרשומים כאן, וכל אחד מהם הפנה לרשומה ב-⁦2026-12-22⁩; 3/4 רשומות DOI עם מחבר האינדקס כיוצר; האחרת: מחבר התוכנה המקורית; ‎1 תיקיות עבודה למאמרים במאגר הזה; מספר המאגרים שהן מקשרות אליהם: 1" src="assets/brand/cards-he-light.svg" width="100%">
</picture>

**מאמר:** למאגר אין מאמר משלו. [`papers/yape-cellular-autonomy`](papers/yape-cellular-autonomy/) היא תיקיית עבודה שמורה לחומרים הקשורים לכתב היד; כיום יש בה README ו-changelog ריק, והיא מקשרת למאגר [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), שמתאר את עצמו כמחקר סימולציה שנרשם מראש, עם הרצות שנאטמו ומאמר באנגלית ובפורטוגזית. האינדקס הזה לא מונה DOI למאגר זה.

## מה המאגר תורם

1. **רשימה אחת של המקומות שבהם העבודה מתפרסמת.** 6 מאגרים ציבוריים (5 מודגשים, 1 מקושר רק מתיקיית המאמר) ו-4 DOI של Zenodo, בטבלה שלמטה וב-[`papers.json`](papers.json), שתוכנית יכולה לקרוא.
2. **כל DOI נבדק מול המקור שלו.** לכל אחד מ-4 ה-DOI, `papers.json` רושם את הכותרת, הגרסה, תאריך הפרסום, סוג המשאב והיוצרים ש-Zenodo סיפקה ב-2026-12-22; שאילתה ל-doi.org עבור אותו DOI החזירה את אותה כותרת. `scripts/check_index.py --online` שולח שוב שאילתות ל-doi.org, את הרשומות ב-Zenodo ואת המאגרים ב-GitHub ומדווח על כל שדה שונה.
3. **סתירה בין הטקסט לנתונים גורמת לבדיקה להיכשל.** המספרים שבתמונות ובחמשת קובצי ה-README נקראים מ-`papers.json` ונבדקים על ידי [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py); לכל מאגר יש שורה אחת בטבלת התוצאות, עם ה-DOI שלו כשיש לו כזה, וכל DOI וכל קישור למאגר ב-README הזה חייבים להופיע ב-`papers.json`. האפשרות `--online` בודקת אם `papers.json` עדיין תואם את המקורות.

## הדגמה בפעולה

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/check-dark.gif">
  <img alt="הקלטת מסוף: python3 -I scripts/check_index.py מציג כל DOI של האינדקס עם המאגר, הגרסה והתאריך שלו, מסתיים בשורה שאומרת index consistent, ואחר כך הבדיקות עוברות" src="assets/demo/check-light.gif" width="760">
</picture>
</p>

## במבט חטוף

|  |  |
|---|---|
| תחום | מאמרים, תוצרי תוכנה ותוצרים המיועדים לפרסום גרסאות; לא מופיע אף מערך נתונים |
| תחומי מחקר | מערכות וכלים של בינה מלאכותית; סימולציה ומערכות מורכבות; חוסן סייבר-פיננסי; תשתית תוכנה אקדמית |
| מודל תפעול | אינדקס כאן; המימוש, הבדיקות וה-releases נמצאים בכל מאגר מקושר |
| מאגרים מקושרים | 6 (5 מודגשים, 1 רק מתיקיית המאמר) |
| DOI של Zenodo שמופיעים | 4, כולם DOI של גרסה (ה-DOI המשותף לכל הגרסאות נמצא ב-`papers.json`), וכל הרשומות מסוג תוכנה |
| תיקיות עבודה של מאמרים | 1 |
| תמונת מצב | 2026-12-22 |
| קוד | `scripts/` ו-`tests/`: Python 3.10+; הספרייה הסטנדרטית מספיקה, ובדיקה אחת משתמשת גם ב-Pillow כשהיא מותקנת |

## התחלה מהירה

```bash
git clone https://github.com/ulissesflores/ulissesflores-research.git
cd ulissesflores-research
python3 -I scripts/check_index.py            # לא מקוון: papers.json מול ה-README הזה
python3 -I scripts/check_index.py --online   # שולח גם שאילתה ל-doi.org עבור כל DOI
python3 -m unittest discover -s tests        # התמונות וחמשת קובצי ה-README
```

הפלט הצפוי של הבדיקה הלא מקוונת:

```text
[OK] 10.5281/zenodo.18343438  repo2llm  v0.1.1  2026-01-22  software
[OK] 10.5281/zenodo.19244059  mit508-techgrowth-des  v1.0.0  2026-03-27  software
[OK] 10.5281/zenodo.18275035  cyberfinancial-resilience-lrblstm  v0.1.1  2026-01-17  software
[OK] 10.5281/zenodo.19189253  mirofish-citation-edition  0.1.2-citation.1  2026-03-23  software
6 repositories linked, 4 DOIs listed, 3 records name the author as creator, 1 paper workspace
snapshot 2026-12-22: index consistent
```

עם `--online` מוצגות שורות נוספות: אחת מ-doi.org ואחת מהרשומה ב-Zenodo לכל DOI, ואחת מהמאגר ב-GitHub לכל פריט.

## תוצאות

תוכן האינדקס נכון ל-2026-12-22:

| מאגר | DOI רשום | רשומה ב-Zenodo | יוצר ברשומה |
|---|---|---|---|
| [repo2llm](https://github.com/ulissesflores/repo2llm) (נרשם קודם בשם `llm-contextizer`) | [10.5281/zenodo.18343438](https://doi.org/10.5281/zenodo.18343438) | v0.1.1, 2026-01-22 | Flores, Carlos Ulisses |
| [mit508-techgrowth-des](https://github.com/ulissesflores/mit508-techgrowth-des) | [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059) | v1.0.0, 2026-03-27 | Flores, Carlos Ulisses |
| [cyberfinancial-resilience-lrblstm](https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm) | [10.5281/zenodo.18275035](https://doi.org/10.5281/zenodo.18275035) | v0.1.1, 2026-01-17 | Flores, Carlos Ulisses |
| [odisseo-signal-atlas](https://github.com/ulissesflores/odisseo-signal-atlas) | אין DOI רשום | — | — |
| [mirofish-citation-edition](https://github.com/ulissesflores/mirofish-citation-edition) | [10.5281/zenodo.19189253](https://doi.org/10.5281/zenodo.19189253) | 0.1.2-citation.1, 2026-03-23 | BaiFu (מחבר התוכנה המקורית) |
| [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) (מקושר מתיקיית המאמר) | אין DOI רשום | — | — |

- ה-DOI הרשומים הם DOI של גרסה. עבור `repo2llm`, ה-DOI המשותף לכל הגרסאות, 10.5281/zenodo.18343437, מפנה אל 10.5281/zenodo.18343563, רשומה שנייה של אותה גרסה v0.1.1, שפורסמה באותו יום; הרשומה האחרת היא זו שה-DOI שלה הוא 10.5281/zenodo.18343438, והוא הרשום באינדקס.
- `repo2llm` הוא השם הנוכחי של המאגר שהאינדקס הזה קישר אליו בעבר בשם `llm-contextizer`; GitHub מפנה מהשם הישן. הרשומה ב-Zenodo נושאת את הכותרת "LLM Contextizer".
- `mirofish-citation-edition` הוא fork של התוכנה המקורית. הרשומה שלו ב-Zenodo מציינת את מחבר התוכנה המקורית כיוצר, והתיאור שלה מציין את מחבר האינדקס הזה כעורך וכאוצר של המהדורה שהוכנה לציטוט.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img alt="מה האינדקס מונה, לפי papers.json: מאגרים מקושרים ‎6; מודגשים ב-README ‎5; עם DOI של Zenodo רשום ‎4; רשומות DOI שהמחבר מופיע בהן כיוצר ‎3; תיקיות עבודה של מאמרים ‎1" src="assets/brand/chart-he-light.svg" width="100%">
</picture>

## מה נטען ומה לא נטען

| נטען (ונבדק) | לא נטען |
|---|---|
| `papers.json` מונה 6 מאגרים ו-4 DOI; לכל מאגר יש שורה אחת בטבלת התוצאות, עם ה-DOI שלו אם יש לו כזה, וה-README הזה לא מצטט שום DOI או מאגר ש-`papers.json` אינו רושם | שהרשימה שלמה: אלה לא כל המאגרים ולא כל ה-DOI של המחבר |
| ב-2026-12-22 כל אחד מ-4 ה-DOI הפנה לרשומה דרך doi.org ו-Zenodo סיפקה את הכותרת, הגרסה והתאריך שנרשמו | שהם עדיין מפנים לרשומות היום, או שהגרסה הרשומה היא האחרונה |
| 4 הרשומות הן מסוג תוכנה ו-3 מהן מציינות את מחבר האינדקס הזה כיוצר | שאחד ממזהי ה-DOI שמופיעים כאן מצביע על מאמר: אף אחד מהם אינו מצביע על מאמר |
| המספרים שבתמונות ובחמשת קובצי ה-README תואמים לנתונים שב-`papers.json` | טענות לגבי התוכן או התוצאות של המאגרים המקושרים: לכל אחד יש טענות ובדיקות משלו |
| התיקייה `papers/yape-cellular-autonomy` קיימת ומכילה README ו-changelog ריק | שקובץ כלשהו של כתב היד, או המאמר עצמו, נמצא במאגר הזה: אף אחד מהם אינו נמצא |

## שלמות

למאגר הזה אין חותם גיבוב (hash): הוא מחזיק אינדקס, לא תוצאות. מה שאפשר לבדוק הוא ההתאמה בין האינדקס, הטקסט והמקורות:

```bash
python3 -I scripts/check_index.py            # papers.json וה-README הזה תואמים, בשני הכיוונים
python3 -I scripts/check_index.py --online   # doi.org מחזיר את הכותרות שנרשמו ב-papers.json
```

תהליך ה-CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) מריץ את הבדיקה הלא מקוונת ואת הבדיקות ב-pull requests אל `main`.

## מבנה

```text
papers.json                 האינדקס: מאגרים, DOI, תיקיות מאמרים (תמונת מצב מתוארכת)
scripts/check_index.py      האינדקס מול ה-README; --online שולח שאילתה ל-doi.org
tests/                      הערכים המספריים בתמונות, בחמשת קובצי ה-README ובבדיקת האינדקס
assets/brand/               באנר, כרטיסים וגרף של ה-README (נוצרים מ-papers.json)
assets/demo/                הקלטת מסוף
papers/                     תיקיות עבודה של מאמרים
docs/                       החלטות (adr/) וקובצי קהילה בארבע שפות נוספות
.github/                    CI, CodeQL, Scorecard, טפסים לפתיחת issues
CITATION.cff, LICENSE, ...  מטא-נתוני ציטוט, רישיון, מדיניות
```

## איך לתרום, אבטחה, רישיון

[docs/community/CONTRIBUTING.he.md](docs/community/CONTRIBUTING.he.md) · [docs/community/CODE_OF_CONDUCT.he.md](docs/community/CODE_OF_CONDUCT.he.md) · [SECURITY.md](SECURITY.md) (דווחו על פגיעויות באופן פרטי; באנגלית בלבד) · רישיון: [CC BY 4.0](LICENSE), כפי ש-`LICENSE` מצהיר; הסקריפטים והבדיקות נושאים אותו בכותרותיהם; סימן המעבדה אינו כלול בו, ראו [`NOTICE`](NOTICE).

## מחבר

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![אתר](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

קישורים נוספים: [LinkedIn](https://linkedin.ulissesflores.com).

## איך לצטט

למאגר הזה אין DOI משלו (בקובץ `CITATION.cff` לא מצוין DOI). כדי לצטט עבודה שמופיעה כאן, צטטו את העבודה עצמה: השתמשו ב-DOI שבטבלה שלמעלה, שמזהה גרסה מסוימת; ה-DOI המשותף לכל הגרסאות של כל רשומה נמצא ב-`papers.json`. כדי לצטט את האינדקס עצמו, השתמשו ברשומה שלהלן. מטא-נתונים לקריאה ממוחשבת: [`CITATION.cff`](CITATION.cff) ו-[`codemeta.json`](codemeta.json).

```bibtex
@software{flores_ulissesflores_research,
  author = {Flores, Carlos Ulisses},
  title  = {Ulisses Flores Research},
  year   = {2026},
  url    = {https://github.com/ulissesflores/ulissesflores-research}
}
```

## מקורות יסוד

- ממשק ה-REST של Zenodo, מקור שדות הרשומות: <https://developers.zenodo.org/>
- Citation File Format: <https://citation-file-format.github.io/>
- CodeMeta: <https://codemeta.github.io/>

</div>

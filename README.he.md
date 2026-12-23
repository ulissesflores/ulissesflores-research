<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img alt="ulissesflores-research: 44 רשומות Zenodo, 28 מאגרים ציבוריים ועוד 41 עבודות ב-ORCID, נספרו מתוך ORCID, Zenodo ו-GitHub ב-⁦2026-12-23⁩." src="assets/brand/banner-he-light.svg" width="100%">
</picture>

# Ulisses Flores Research

**אינדקס של 44 רשומות Zenodo של המחבר, של המאגרים הקשורים אליהן ושל העבודות ב-ORCID בלי DOI של Zenodo, כפי שנקראו ב-2026-12-23.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

![רישיון: CC BY 4.0](https://img.shields.io/badge/רישיון-CC--BY--4.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![DOI שנבדקו 44/44](https://img.shields.io/badge/DOI%20שנבדקו-44%2F44-0f766e)
![תמונת מצב 2026-12-23](https://img.shields.io/badge/תמונת%20מצב-2026--12--23-c2410c)

</div>

<div dir="rtl">

> [!IMPORTANT]
> **ממצא.** ב-2026-12-23 היו למחבר **44** רשומות ב-Zenodo, הקשורות ל-**28** מאגרים ציבוריים; כל DOI של יצירה הפנה ב-doi.org לכותרת שנרשמה ב-[`papers.json`](papers.json). ל-**41** עבודות נוספות ב-ORCID אין DOI של Zenodo, והן מופיעות בנפרד. גם מהדורת ציטוט של תוכנה של מחבר אחר מופיעה בנפרד, עם היוצר המקורי.

> [!WARNING]
> **תמונת מצב, לא עדכון שוטף.** השדות ב-`papers.json` נקראו ב-2026-12-23; לרשומות Zenodo מתווספות גרסאות חדשות ושום דבר כאן לא מעדכן אותן. כדי לקרוא שוב את המקורות, הריצו `python3 -I scripts/check_index.py --online`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img alt="‎44 רשומות Zenodo, אחת לכל DOI של היצירה עם הגרסה העדכנית ביותר; 44/44 DOI של היצירות שב-doi.org הפנו לכותרת הרשומה ב-⁦2026-12-23⁩; ‎28 מאגרים ציבוריים המקושרים מהאינדקס, בלי מהדורת ציטוט אחת; ‎41 עבודות ב-ORCID בלי DOI של Zenodo, מופיעות בנפרד" src="assets/brand/cards-he-light.svg" width="100%">
</picture>

**מאמר:** למאגר אין מאמר משלו. [`papers/yape-cellular-autonomy`](papers/yape-cellular-autonomy/) היא תיקיית עבודה שמורה לחומרים הקשורים לכתב היד; כיום יש בה README ו-changelog ריק, והיא מקשרת למאגר [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), שרשומות ה-Zenodo שלו נמצאות בקבוצת הסימולציה והחוסן.

## מה המאגר תורם

1. **רשימה אחת של רשומות Zenodo של המחבר.** 44 רשומות, אחת לכל DOI של היצירה עם הגרסה העדכנית ביותר, בשלוש קבוצות, בטבלאות שלמטה וב-[`papers.json`](papers.json), שתוכנית יכולה לקרוא. אלה הרשומות שמציינות את ה-ORCID של המחבר, שנמצאו דרך ה-API הציבורי של Zenodo.
2. **כל DOI של היצירה נבדק מול המקור שלו.** לכל DOI של היצירה, `papers.json` רושם את הכותרת, הגרסה העדכנית ביותר, תאריך הפרסום, סוג המשאב והיוצרים ש-Zenodo סיפקה ב-2026-12-23, ואת העבודות ב-ORCID שמפרטות אותו; שאילתה ל-doi.org עבור אותו DOI החזירה את אותה כותרת. `scripts/check_index.py --online` קורא שוב את ORCID, Zenodo, doi.org ו-GitHub ומדווח על ההבדלים שהוא מוצא; הוא אינו משווה איזה מאגר שייך לאיזו רשומה.
3. **סתירה בין הטקסט לנתונים גורמת לבדיקה להיכשל.** המספרים שבתמונות ובחמשת קובצי ה-README נקראים מ-`papers.json` ונבדקים על ידי [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py); לכל רשומה יש שורה אחת בטבלאות שלמטה, וכל DOI וכל קישור למאגר ב-README הזה חייבים להופיע ב-`papers.json`. האפשרות `--online` קוראת שוב את המקורות ומדווחת על הבדלים.

## הדגמה בפעולה

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/check-dark.gif">
  <img alt="הקלטת מסוף: python3 -I scripts/check_index.py מדווח על כל קבוצה באינדקס ועל העבודות ב-ORCID, מסתיים בשורה שאומרת index consistent, ואחר כך הבדיקות עוברות" src="assets/demo/check-light.gif" width="760">
</picture>
</p>

## במבט חטוף

|  |  |
|---|---|
| תחום | רשומות Zenodo של המחבר (תוכנה, פרסומים, מערכי נתונים), המאגרים שלהן, מהדורת ציטוט אחת והעבודות ב-ORCID בלי DOI של Zenodo |
| תחומי מחקר | סוכני בינה מלאכותית ותוכנה; סימולציה וחוסן; נתונים, סטטיסטיקה וביקורות |
| מודל פעולה | אינדקס כאן; העבודה עצמה נמצאת במאגרים המקושרים |
| רשומות Zenodo שמופיעות | 44, אחת לכל DOI של היצירה: 24 מסוג תוכנה, 16 פרסומים, 4 מערכי נתונים |
| מאגרים מקושרים | 28 הקשורים לרשומות, ובנוסף המאגר של מהדורת הציטוט ומאגר אחד בלי DOI ברשימה, שניהם בנפרד |
| עבודות ב-ORCID | 85: ל-44 יש DOI של Zenodo, ל-41 אין |
| תיקיות עבודה של מאמרים | 1 |
| תמונת מצב | 2026-12-23 |
| קוד | `scripts/` ו-`tests/`: Python 3.10+; הספרייה הסטנדרטית מספיקה, ובדיקה אחת משתמשת גם ב-Pillow כשהיא מותקנת |

## התחלה מהירה

```bash
git clone https://github.com/ulissesflores/ulissesflores-research.git
cd ulissesflores-research
python3 -I scripts/check_index.py            # לא מקוון: papers.json מול README.md
python3 -I scripts/check_index.py --online   # קורא גם את ORCID, Zenodo, doi.org ו-GitHub
python3 -m unittest discover -s tests        # התמונות וחמשת קובצי ה-README
```

הפלט הצפוי של הבדיקה הלא מקוונת:

```text
[OK] AI agents and software      21 records, 21 README rows agree
[OK] Simulation and resilience    9 records, 9 README rows agree
[OK] Data, statistics and audits 14 records, 14 README rows agree
[OK] citation edition: creator BaiFu, not the author
[OK] ORCID: 44 works with a Zenodo DOI, 41 of 41 without one listed apart
44 Zenodo records, 28 repositories, 1 citation edition, 41 ORCID works, no Zenodo DOI
snapshot 2026-12-23: index consistent
```

עם `--online` מוצגת שורה לכל מקור (ORCID, Zenodo, doi.org, GitHub); `--verbose` מציג כל DOI.

## תוצאות

מה האינדקס מונה ב-2026-12-23. הטבלאות מציגות את ה-DOI של היצירה (הוא תמיד מפנה לגרסה העדכנית ביותר), את הגרסה העדכנית ביותר עם ה-DOI שלה, את סוג המשאב ב-Zenodo ואת מאגר היצירה.

### סוכני בינה מלאכותית ותוכנה

| יצירה | DOI של היצירה | הגרסה העדכנית | סוג | מאגר |
|---|---|---|---|---|
| LLM Contextizer | [10.5281/zenodo.18343437](https://doi.org/10.5281/zenodo.18343437) | [v0.1.1, 2026-01-22](https://doi.org/10.5281/zenodo.18343563) | תוכנה | [repo2llm](https://github.com/ulissesflores/repo2llm) |
| ASP — Anticipating Shadow Points | [10.5281/zenodo.20276631](https://doi.org/10.5281/zenodo.20276631) | [2.0.0, 2026-11-09](https://doi.org/10.5281/zenodo.24090006) | תוכנה | [anticipating-shadow-points](https://github.com/ulissesflores/anticipating-shadow-points) |
| ASP: An Operational Pre-Mortem Skill for LLM Coding Agents | [10.5281/zenodo.24065968](https://doi.org/10.5281/zenodo.24065968) | [2.4, 2026-11-21](https://doi.org/10.5281/zenodo.24410420) | פרסום | - |
| Graceful Refusals as Unsignalled Failures | [10.5281/zenodo.24065934](https://doi.org/10.5281/zenodo.24065934) | [2.5, 2026-12-22](https://doi.org/10.5281/zenodo.25514569) | פרסום | [anticipating-shadow-points](https://github.com/ulissesflores/anticipating-shadow-points) |
| One Sentence Before the Plan | [10.5281/zenodo.24410436](https://doi.org/10.5281/zenodo.24410436) | [1.0, 2026-11-21](https://doi.org/10.5281/zenodo.24410437) | פרסום | - |
| Claim records and what a coding agent says | [10.5281/zenodo.24471761](https://doi.org/10.5281/zenodo.24471761) | [1.1.0, 2026-11-24](https://doi.org/10.5281/zenodo.24489693) | תוכנה | [eilikrineia-study](https://github.com/ulissesflores/eilikrineia-study) |
| Claim records and what a coding agent says: raw trial archive | [10.5281/zenodo.24450522](https://doi.org/10.5281/zenodo.24450522) | [2026-11-23](https://doi.org/10.5281/zenodo.24450523) | מערך נתונים | [eilikrineia-study](https://github.com/ulissesflores/eilikrineia-study) |
| eilikrineia | [10.5281/zenodo.23752630](https://doi.org/10.5281/zenodo.23752630) | [1.0.1, 2026-10-30](https://doi.org/10.5281/zenodo.23820676) | תוכנה | [eilikrineia](https://github.com/ulissesflores/eilikrineia) |
| mythos-5-1-travas | [10.5281/zenodo.23287128](https://doi.org/10.5281/zenodo.23287128) | [1.0.0, 2026-10-10](https://doi.org/10.5281/zenodo.23287178) | תוכנה | [mythos-5-1-travas](https://github.com/ulissesflores/mythos-5-1-travas) |
| self-hosted-profile-mcp | [10.5281/zenodo.25531596](https://doi.org/10.5281/zenodo.25531596) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535136) | תוכנה | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consent Before Login (English) | [10.5281/zenodo.25531632](https://doi.org/10.5281/zenodo.25531632) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531633) | פרסום | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consentimento antes do login (português) | [10.5281/zenodo.25531636](https://doi.org/10.5281/zenodo.25531636) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531637) | פרסום | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consentimiento antes del inicio de sesión (español) | [10.5281/zenodo.25531638](https://doi.org/10.5281/zenodo.25531638) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531639) | פרסום | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| Consenso prima del login (italiano) | [10.5281/zenodo.25531641](https://doi.org/10.5281/zenodo.25531641) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25531642) | פרסום | [self-hosted-profile-mcp](https://github.com/ulissesflores/self-hosted-profile-mcp) |
| The self-correction ceiling | [10.5281/zenodo.24041990](https://doi.org/10.5281/zenodo.24041990) | [0.1.1, 2026-11-07](https://doi.org/10.5281/zenodo.24043823) | תוכנה | [self-correction-ceiling](https://github.com/ulissesflores/self-correction-ceiling) |
| claude-bootstrap | [10.5281/zenodo.21894809](https://doi.org/10.5281/zenodo.21894809) | [v1.0.0, 2026-08-11](https://doi.org/10.5281/zenodo.21894824) | תוכנה | [claude-bootstrap](https://github.com/ulissesflores/claude-bootstrap) |
| llm-memory-meter | [10.5281/zenodo.21941274](https://doi.org/10.5281/zenodo.21941274) | [1.0.0, 2026-08-15](https://doi.org/10.5281/zenodo.21941290) | תוכנה | [llm-memory-meter](https://github.com/ulissesflores/llm-memory-meter) |
| Who Holds the Lantern? | [10.5281/zenodo.25534302](https://doi.org/10.5281/zenodo.25534302) | [1.0.0-rc1, 2026-12-22](https://doi.org/10.5281/zenodo.25534303) | תוכנה | [who-holds-the-lantern](https://github.com/ulissesflores/who-holds-the-lantern) |
| noisy-tv-instrumentation | [10.5281/zenodo.21764607](https://doi.org/10.5281/zenodo.21764607) | [1.0.0, 2026-08-03](https://doi.org/10.5281/zenodo.21764625) | תוכנה | [noisy-tv-instrumentation](https://github.com/ulissesflores/noisy-tv-instrumentation) |
| The Noisy TV in the Measurement Channel | [10.5281/zenodo.22112679](https://doi.org/10.5281/zenodo.22112679) | [v1.0.0, 2026-08-26](https://doi.org/10.5281/zenodo.22112936) | תוכנה | [noisy-tv-measurement-channel](https://github.com/ulissesflores/noisy-tv-measurement-channel) |
| Pre-registration, Time 1: Playing the equilibrium prescription | [10.5281/zenodo.25537495](https://doi.org/10.5281/zenodo.25537495) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25537496) | פרסום | - |

### סימולציה וחוסן

| יצירה | DOI של היצירה | הגרסה העדכנית | סוג | מאגר |
|---|---|---|---|---|
| Cellular Inference Mesh | [10.5281/zenodo.20108648](https://doi.org/10.5281/zenodo.20108648) | [0.4.0, 2026-12-22](https://doi.org/10.5281/zenodo.25517862) | תוכנה | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| O que a taxa de contingência move no p99 (português) | [10.5281/zenodo.25514742](https://doi.org/10.5281/zenodo.25514742) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25514743) | פרסום | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| What the fallback rate moves in the p99 (English) | [10.5281/zenodo.25514766](https://doi.org/10.5281/zenodo.25514766) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25514767) | פרסום | [cellular-inference-mesh](https://github.com/ulissesflores/cellular-inference-mesh) |
| TechGrowth DES | [10.5281/zenodo.19244058](https://doi.org/10.5281/zenodo.19244058) | [v1.0.0, 2026-03-27](https://doi.org/10.5281/zenodo.19244059) | תוכנה | [mit508-techgrowth-des](https://github.com/ulissesflores/mit508-techgrowth-des) |
| Blast-Radius Containment | [10.5281/zenodo.20769939](https://doi.org/10.5281/zenodo.20769939) | [1.0.0, 2026-06-20](https://doi.org/10.5281/zenodo.20769940) | תוכנה | [blast-radius-containment](https://github.com/ulissesflores/blast-radius-containment) |
| Cyber-Financial Resilience via Little's Law and Bayesian LSTM (LR-BLSTM) | [10.5281/zenodo.18275034](https://doi.org/10.5281/zenodo.18275034) | [v0.1.1, 2026-01-17](https://doi.org/10.5281/zenodo.18275035) | תוכנה | [cyberfinancial-resilience-lrblstm](https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm) |
| Yape architecture simulation (replication package) | [10.5281/zenodo.18641335](https://doi.org/10.5281/zenodo.18641335) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535239) | תוכנה | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |
| The price of isolation (English) | [10.5281/zenodo.25533199](https://doi.org/10.5281/zenodo.25533199) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25533200) | פרסום | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |
| O preço do isolamento (português) | [10.5281/zenodo.25533202](https://doi.org/10.5281/zenodo.25533202) | [3.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25533204) | פרסום | [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim) |

### נתונים, סטטיסטיקה וביקורות

| יצירה | DOI של היצירה | הגרסה העדכנית | סוג | מאגר |
|---|---|---|---|---|
| Mortality and violence against LGBT+ people in Brazil: data, code and checks | [10.5281/zenodo.23873858](https://doi.org/10.5281/zenodo.23873858) | [1.3.0, 2026-11-28](https://doi.org/10.5281/zenodo.24635451) | מערך נתונים | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Mortality and violence against LGBT+ people in Brazil (English) | [10.5281/zenodo.24487060](https://doi.org/10.5281/zenodo.24487060) | [1.0.0, 2026-11-27](https://doi.org/10.5281/zenodo.24487061) | פרסום | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Mortalidade e violência contra pessoas LGBT+ no Brasil (português) | [10.5281/zenodo.24487045](https://doi.org/10.5281/zenodo.24487045) | [1.0.0, 2026-11-27](https://doi.org/10.5281/zenodo.24487046) | פרסום | [lgbt-indicador-violencia](https://github.com/ulissesflores/lgbt-indicador-violencia) |
| Does a mayor improve a city beyond chance? | [10.5281/zenodo.24044367](https://doi.org/10.5281/zenodo.24044367) | [1.0.0, 2026-11-08](https://doi.org/10.5281/zenodo.24045296) | תוכנה | [rifle-gap-bias](https://github.com/ulissesflores/rifle-gap-bias) |
| When the threshold matters more than the model | [10.5281/zenodo.21708708](https://doi.org/10.5281/zenodo.21708708) | [1.2.1, 2026-12-11](https://doi.org/10.5281/zenodo.25081828) | תוכנה | [operating-point-dominance](https://github.com/ulissesflores/operating-point-dominance) |
| Grounding Doesn't Pay | [10.5281/zenodo.21445129](https://doi.org/10.5281/zenodo.21445129) | [v0.1.1, 2026-07-19](https://doi.org/10.5281/zenodo.21445390) | תוכנה | [grounding-doesnt-pay](https://github.com/ulissesflores/grounding-doesnt-pay) |
| Brazil governments fact-check and X-ray | [10.5281/zenodo.23604103](https://doi.org/10.5281/zenodo.23604103) | [1.1.0, 2026-11-04](https://doi.org/10.5281/zenodo.23935141) | מערך נתונים | [brazil-governments-factcheck](https://github.com/ulissesflores/brazil-governments-factcheck) |
| When a trial registry outsources its own search (ReBEC) | [10.5281/zenodo.22102596](https://doi.org/10.5281/zenodo.22102596) | [1.1.1, 2026-09-04](https://doi.org/10.5281/zenodo.22311110) | פרסום | [rebec-search-fidelity](https://github.com/ulissesflores/rebec-search-fidelity) |
| Escada de formulação | [10.5281/zenodo.23111438](https://doi.org/10.5281/zenodo.23111438) | [1.0.0, 2026-10-02](https://doi.org/10.5281/zenodo.23111548) | תוכנה | [eleicao-2026-escada-de-formulacao](https://github.com/ulissesflores/eleicao-2026-escada-de-formulacao) |
| Block storage decides the bill | [10.5281/zenodo.21955051](https://doi.org/10.5281/zenodo.21955051) | [1.7.1, 2026-08-16](https://doi.org/10.5281/zenodo.21968989) | תוכנה | [block-storage-tco](https://github.com/ulissesflores/block-storage-tco) |
| Accuracy without economic edge (English) | [10.5281/zenodo.25532860](https://doi.org/10.5281/zenodo.25532860) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25535596) | תוכנה | [lstm-asset-prediction-sharpe-decoupling](https://github.com/ulissesflores/lstm-asset-prediction-sharpe-decoupling) |
| Acurácia sem vantagem econômica (português) | [10.5281/zenodo.25532921](https://doi.org/10.5281/zenodo.25532921) | [1.0.0, 2026-12-22](https://doi.org/10.5281/zenodo.25532922) | פרסום | [lstm-asset-prediction-sharpe-decoupling](https://github.com/ulissesflores/lstm-asset-prediction-sharpe-decoupling) |
| Context-Window Occupancy vs. Per-Token Separability | [10.5281/zenodo.23022566](https://doi.org/10.5281/zenodo.23022566) | [0.1.0, 2026-09-28](https://doi.org/10.5281/zenodo.23022567) | תוכנה | [context-window-occupancy](https://github.com/ulissesflores/context-window-occupancy) |
| Frequency of source-code and pre-release leaks (replication package) | [10.5281/zenodo.25537610](https://doi.org/10.5281/zenodo.25537610) | [1.0.0-rc1, 2026-12-22](https://doi.org/10.5281/zenodo.25537611) | מערך נתונים | [gta6-leak-frequency](https://github.com/ulissesflores/gta6-leak-frequency) |

### מהדורת ציטוט של תוכנה של מחבר אחר

| מהדורה | DOI של היצירה | הגרסה העדכנית | יוצר ברשומה | מאגר |
|---|---|---|---|---|
| MiroFish Citation Edition | [10.5281/zenodo.19189252](https://doi.org/10.5281/zenodo.19189252) | [0.1.2-citation.1, 2026-03-23](https://doi.org/10.5281/zenodo.19189253) | BaiFu | [mirofish-citation-edition](https://github.com/ulissesflores/mirofish-citation-edition) |

### מאגר ללא DOI ברשימה

| מאגר | DOI |
|---|---|
| [odisseo-signal-atlas](https://github.com/ulissesflores/odisseo-signal-atlas) | לא צוין |

- `repo2llm` (לשעבר `llm-contextizer`): ב-Zenodo יש רשומת v0.1.1 שנייה שפורסמה באותו יום, 10.5281/zenodo.18343438; ה-DOI של היצירה 10.5281/zenodo.18343437 מפנה אל 10.5281/zenodo.18343563.
- `mirofish-citation-edition` הוא fork. רשומת מהדורת הציטוט ב-Zenodo מציינת את BaiFu כיוצר, והתיאור מציין את מחבר האינדקס הזה כעורך וכאוצר של המהדורה. התוכנה אינה עבודה של המחבר.

### עבודות ב-ORCID בלי DOI של Zenodo

מופיעות כפי ש-ORCID מציג אותן, בלי DOI שנוסף כאן. הקישורים הם אלה ש-ORCID רושם; הבדיקה לא פותחת אותם.

<details>
<summary>41 עבודות</summary>

| שנה | כותרת | קישור |
|---|---|---|
| 2026 | Pre-registration, Time 1: Playing the equilibrium prescription: language-model agents in a Kiyotaki and Wright search economy | [עמוד](https://doi.org/10.17605/osf.io/5vhp6) |
| 2025 | A Lei de Little como Vetor de Resiliência e Qualidade: Uma Desconstrução Sistêmica em Projetos de Data Science | [עמוד](https://ulissesflores.com/research/2025-little-law-resilience) |
| 2025 | Análise Preditiva de Ativos Financeiros com Modelos LSTM: Um Estudo de Caso Comparativo entre Bitcoin e Blue-Chips | [עמוד](https://ulissesflores.com/research/2025-lstm-asset-prediction) |
| 2025 | Análise Termodinâmica e Engenharia de Sistemas Híbridos de Resfriamento Radiativo (PDRC) e Evaporativo em Edificações | [עמוד](https://ulissesflores.com/whitepapers/2025-hybrid-cooling-thermodynamics) |
| 2025 | Arquiteturas Cloudless e Soberania de Dados em IoT: Mitigando Riscos de Vigilância Corporativa | [עמוד](https://ulissesflores.com/whitepapers/2025-iot-data-sovereignty) |
| 2025 | Clube Santo: Plataforma Digital de Ensino Teológico e Comunidade | - |
| 2025 | Detecção de Fraudes em Cartões com Redes Neurais: MLP versus Autoencoder, Regressão Logística e Isolation Forest | [עמוד](https://ulissesflores.com/research/2025-fraud-detection-mlp) |
| 2025 | Gerador de Contexto Semântico e Engenharia de Prompt para LLMs | - |
| 2025 | Orquestração de Ambientes Inteligentes: Integração Tuya, Zigbee e Home Assistant em Edge Computing | - |
| 2025 | Pipeline de Extração e Estruturação de Conhecimento de Mídias Audiovisuais | - |
| 2025 | Prototipagem de Estruturas Modulares em Alumínio e Painéis de Visualização Digital | - |
| 2025 | Simulação de Inteligência de Enxame (Swarm Intelligence) e Autômatos Celulares | - |
| 2024 | Análise Historiográfica e Arqueológica Exaustiva: A Historicidade de Jesus de Nazaré nas Fontes Extrabíblicas | [עמוד](https://ulissesflores.com/research/2024-historicity-jesus-archaeology) |
| 2024 | Arquitetura de Microsserviços em Ambiente Serverless e Conteinerização | - |
| 2024 | Bitcoin como Ativo de Reserva e a Teoria da Moeda na Escola Austríaca: Uma Abordagem Praxeológica | [עמוד](https://ulissesflores.com/research/2024-bitcoin-praxeology) |
| 2024 | Canonização Escribal: Análise Histórico-Crítica da Formação do Cânon do Antigo Testamento sob a Égide de Esdras | [עמוד](https://ulissesflores.com/research/2024-scribal-canonization-ezra) |
| 2024 | Codex Hash Algo-Trading: Sistema Estocástico de Arbitragem e Alta Frequência (HFT) | - |
| 2024 | Fundamentos Transcendentes da Ordem Econômica: Uma Análise Institucional da Moeda e da Ineficiência Extrativa | [עמוד](https://ulissesflores.com/essays/2024-theology-economic-order) |
| 2024 | Implementação de Ring Signatures e Endereços Furtivos para Privacidade Financeira em DLTs | [עמוד](https://ulissesflores.com/whitepapers/2024-ring-signatures-privacy) |
| 2024 | Interface de Conversação Natural via Integração de APIs de LLM e Mensageria Instantânea | - |
| 2024 | Interface de Conversação Natural via Integração de APIs de LLM e Mensageria Instantânea (Módulo II) | - |
| 2024 | Plataforma de Análise de Dados Políticos e Monitoramento Legislativo | - |
| 2024 | Protocolo de Crowdfunding Privativo: Implementação de Ring Signatures e Tecnologia Monero | - |
| 2024 | Transformação Ágil e Engenharia de Fluxo em Data Science no Agronegócio 4.0: Uma Análise via Método Kanban | [עמוד](https://ulissesflores.com/whitepapers/2024-agritech-agile-flow) |
| 2024 | Tratado Exegético sobre a Representação da Moralidade e Antropologia no Cânon Bíblico | [עמוד](https://ulissesflores.com/essays/2024-exegetical-treatise-anthropology) |
| 2023 | A Coroa e a Cruz: Análise Teológica e Fenomenológica das Aparições Marianas e o Sincretismo Religioso | [עמוד](https://ulissesflores.com/research/2023-marian-apparitions-critique) |
| 2023 | BioBytes: Sistema de Preservação Digital de Memória e Herança Biográfica | - |
| 2023 | Desafios da Herança Digital: Preservação de Memória e Identidade Pós-Mortem em Ambientes Criptografados | [עמוד](https://ulissesflores.com/whitepapers/2023-digital-legacy) |
| 2023 | Gerador de Entropia e Gestão de Chaves Privadas (Key Management System) | - |
| 2023 | O Clube Santo: Arqueologia Espiritual, Teológica e Visual do Metodismo Primitivo em Oxford | [עמוד](https://ulissesflores.com/research/2023-holy-club-methodism) |
| 2023 | Time-Ledger System: Plataforma de Tokenização para Economia do Cuidado | - |
| 2022 | A Teologia da Esperança em Tempos de Crise: Uma Perspectiva de Resiliência Espiritual | [עמוד](https://ulissesflores.com/essays/2022-theology-of-hope) |
| 2022 | Sistema de Validação Estocástica e Análise Combinatória para Loterias Federais | - |
| 2020 | Metodologias Ativas no Ensino de Lógica de Programação com Hardware Livre | [עמוד](https://ulissesflores.com/essays/2020-robotics-education) |
| 2020 | Robótica Educacional e Lógica de Programação para Jovens | - |
| 2019 | Implementação de DLT Permissionada para Aplicações Bancárias | - |
| 2018 | GoldenLeaf: Sistema Embarcado para Controle Ambiental e Agricultura de Precisão | - |
| 2017 | Teoria do Caos: Emergência e Auto-organização em Mercados Não-Lineares | [עמוד](https://ulissesflores.com/essays/2017-chaos-theory-economics) |
| 2016 | Algoritmo de Cálculo Atuarial e Simulação de Aposentadoria | - |
| 2015 | ERP-SIS: Sistema Integrado de Gestão Financeira e Corporativa | - |
| 1998 | Sistemas de Processamento de Dados Financeiros em Ambientes Legados | - |

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img alt="מה האינדקס מונה, לפי papers.json: רשומות Zenodo (DOI של היצירות) ‎44; סוכני בינה מלאכותית ותוכנה ‎21; סימולציה וחוסן ‎9; נתונים, סטטיסטיקה וביקורות ‎14; מאגרים מקושרים ‎28; עבודות ב-ORCID ‎85; עבודות ORCID בלי DOI של Zenodo ‎41; מהדורת ציטוט של תוכנה של מחבר אחר ‎1" src="assets/brand/chart-he-light.svg" width="100%">
</picture>

## מה נטען ומה לא נטען

| נטען | לא נטען |
|---|---|
| `papers.json` מונה 44 רשומות Zenodo (אחת לכל DOI של היצירה), 28 מאגרים, מהדורת ציטוט אחת ו-41 עבודות ב-ORCID בלי DOI של Zenodo; לכל רשומה יש שורה בטבלאות, וה-README הזה לא מצטט שום DOI, וגם לא מאגר מלבד זה, ש-`papers.json` אינו רושם | שהרשימה שלמה: היא כוללת את הרשומות שמציינות את ה-ORCID של המחבר ואת העבודות ש-ORCID מציג, וכן את מהדורת הציטוט ואת המאגר המופיעים בנפרד |
| ב-2026-12-23 כל אחד מ-44 ה-DOI של היצירות הפנה ב-doi.org לכותרת שנרשמה, ו-Zenodo סיפקה את הגרסה העדכנית ביותר, התאריך והיוצרים שנרשמו | שהם עדיין מפנים לרשומות היום, או שהגרסה הרשומה היא עדיין האחרונה |
| מחבר האינדקס הזה מופיע כיוצר ב-44 מתוך 44 הרשומות; 24 מסוג תוכנה, 16 פרסומים ו-4 מערכי נתונים | שרשומה היא מאמר שעבר ביקורת עמיתים: סוג הרשומה ב-Zenodo לא אומר דבר על ביקורת |
| 41 העבודות ב-ORCID בלי DOI של Zenodo מופיעות כפי ש-ORCID מציג אותן, בלי DOI שנוסף | שהקישורים שלהן נפתחו: הבדיקה לא עוקבת אחריהם |
| המספרים שבתמונות ובחמשת קובצי ה-README תואמים לנתונים שב-`papers.json` | טענות לגבי התוכן או התוצאות של המאגרים המקושרים: לכל אחד יש טענות משלו |
| התיקייה `papers/yape-cellular-autonomy` קיימת ומכילה README ו-changelog ריק | שקובץ כלשהו של כתב היד, או המאמר עצמו, נמצא במאגר הזה: אף אחד מהם אינו נמצא |
| `mirofish-citation-edition` מופיע בנפרד כמהדורת ציטוט, והרשומה שלו מציינת את BaiFu כיוצר | שהתוכנה היא עבודה של המחבר: היא אינה |

## שלמות

למאגר הזה אין חותם גיבוב (hash): הוא מחזיק אינדקס, לא תוצאות. מה שאפשר לבדוק הוא ההתאמה בין האינדקס, הטקסט והמקורות:

```bash
python3 -I scripts/check_index.py            # papers.json ו-README.md מתאימים, בשני הכיוונים
python3 -I scripts/check_index.py --online   # קורא שוב את ORCID, Zenodo, doi.org ו-GitHub ומדווח על הבדלים
```

תהליך ה-CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) מריץ את הבדיקה הלא מקוונת ואת הבדיקות ב-pull requests אל `main`.

## מבנה

```text
papers.json                 האינדקס: רשומות Zenodo, מאגרים, מהדורת ציטוט, עבודות ב-ORCID בלי DOI של Zenodo (תמונת מצב מתוארכת)
scripts/check_index.py      האינדקס מול ה-README; --online קורא את ORCID, Zenodo, doi.org ו-GitHub
tests/                      הערכים המספריים בתמונות, בחמשת קובצי ה-README ובבדיקת האינדקס
assets/brand/               באנר, כרטיסים ותרשים של ה-README (נוצרים מ-papers.json)
assets/demo/                הקלטת מסוף
papers/                     תיקיות עבודה של מאמרים
docs/                       החלטות (adr/) וקובצי קהילה בארבע שפות נוספות
.github/                    CI, CodeQL, Scorecard, טפסים לפתיחת issues
CITATION.cff, LICENSE, LICENSES/, ...מטא-נתוני ציטוט, נוסחי רישיון (LICENSES/), מדיניות
```

## איך לתרום, אבטחה, רישיון

[docs/community/CONTRIBUTING.he.md](docs/community/CONTRIBUTING.he.md) · [docs/community/CODE_OF_CONDUCT.he.md](docs/community/CODE_OF_CONDUCT.he.md) · [SECURITY.md](SECURITY.md) (דווחו על פגיעויות באופן פרטי; באנגלית בלבד) · רישיון: טקסט ונתונים ב-[CC BY 4.0](LICENSE), זרימות עבודה וסקריפטים ב-[Apache-2.0](LICENSES/Apache-2.0.txt), עם הכלל לפי נתיב ב-[`REUSE.toml`](REUSE.toml); סימן המעבדה אינו כלול באף אחד מהם, ראו [`NOTICE`](NOTICE).

## מחבר

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![אתר](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

[דף הפרויקט](https://ulissesflores.com/he/repositorios/ulissesflores-research)

קישורים נוספים: [LinkedIn](https://linkedin.ulissesflores.com).

## איך לצטט

למאגר הזה אין DOI משלו (בקובץ `CITATION.cff` לא מצוין DOI). כדי לצטט רשומת Zenodo שמופיעה כאן, צטטו את הרשומה עצמה: השתמשו ב-DOI של היצירה שלה, שתמיד מפנה לגרסה העדכנית ביותר, או, כדי לקבע גרסה אחת, ב-DOI שבעמודה "הגרסה העדכנית". כדי לצטט את האינדקס עצמו, השתמשו ברשומה שלהלן. מטא-נתונים קריאי מכונה: [`CITATION.cff`](CITATION.cff) ו-[`codemeta.json`](codemeta.json).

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

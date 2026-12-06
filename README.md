# עוזר פיזיקה

אפליקציית web פתוחה להוראת פיזיקה בעברית. מורה פיזיקה מדביק את חומר ההוראה שלו (Markdown),האפליקציה מסבירה פיזיקה בסגנון ההוראה שלו — בשתי רמות: תיכון ואוניברסיטה.

כל ממשק המשתמש בעברית (פריסת RTL). קלט מעורב (עברית, אנגלית או שפות אחרות) מתקבל, והפלט בעברית קודם כל.

## תכונות ליבה

1. ממשק להדבקה או העלאה של חומר ההוראה (Markdown, טקסט מצגות, טקסט חופשי).
2. התוכן המודבק הופך לבסיס הידע שמעצב את ההסברים של העוזר.
3. העלאת תמונת בעיה ו-OCR בדפדפן (Tesseract.js).
4. זיהוי נושא הבעיה (למשל חוקי ניוטון, אלקטרומגנטיות).
5. פתרונות מדורגים שלב-אחר-שלב, עם רמז לפני התשובה המלאה.
6. בחירת רמה: תיכון / אוניברסיטה.

## מבנה הרפו

```
app/
  main.py             שרת FastAPI
  markdown_parser.py  מנתח Markdown ל-JSON
  tutor.py            זיהוי נושא ופתרונות מדורגים
data/
  knowledge_base.json  בסיס הידע (נושאים מובנים)
static/
  index.html          ממשק קדמי בעברית (RTL)
כל ממשק המשתמש בעברית (פריסת RTL). קלט מעורב (עברית, אנגלית או שפות אחרות) מתקבל, והפלט בעברית קודם כל.
  style.css           עיצוב
  app.js              Frontend + OCR
tests/
  test_api.py         בדיקות API
```

## הרצה מקומית

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

 פותחים את http://localhost:8000 בדפדפן.

> האפליקציה רצה מקומית בלבד (localhost) — אין פריסה אוטומטית.

## פורמט Markdown לקליטת חומר

```markdown
# Topic: <נושא בעברית>
<פסקאות הסבר>
## Formula: <נוסחה>
### Example: Problem
Problem: <ניסוח הבעיה>
- Step 1: ...
- Step 2: ...
### Tips
- טיפ 1
- טיפ 2
```

## API

| Method | Path | תיאור |
|--------|------|-------|
| GET | `/api/health` | בדיקת תקינות |
| GET | `/api/topics` | רשימת נושאים |
| GET | `/api/topics/{id}` | נושא מלא |
| POST | `/api/materials` | הוספת חומר בטקסט (form) |
| POST | `/api/materials/upload` | העלאת קובץ חומר |
| POST | `/api/analyze` | ניתוח בעיה: `{text, level}` |

## בדיקות

```bash
pip install httpx pytest
pytest tests/ -q
```

## רישיון

MIT — ראו LICENSE.

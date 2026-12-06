# הנחיות לתרומה

כל טקסט מוצג למשתמש חייב להיות בעברית (פריסת RTL).

## איך לתרום

1. Fork את הרפו וצור רשימה descriptive: `feature/<short-name>`.
2. בצע שינויים קטנים ובדוק מקומית:
   ```bash
   pip install -r requirements.txt httpx pytest
   pytest tests/ -q
   uvicorn app.main:app --reload --port 8000
   ```
3. פתח pull request עם תיאור של מה השתנה ולמה.

## סגנון קוד

- שרת: Python, FastAPI, בלי הוספת תלויות לא נחובות.
- צד לקוח: HTML/CSS/JS פשוט, עברית תחילה, RTL.
- כל המחזות המוצגות למשתמש בעברית.
- אין סודות או מפתחות בקוד או בהוימות.

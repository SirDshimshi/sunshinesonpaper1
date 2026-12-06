import re
from typing import Any

TOPIC_KEYWORDS: dict[str, list[str]] = {
    "newton_laws": [
        "ניוטון", "כוח", "force", "מסה", "תאוצה", "acceleration", "f = m", "f=m",
        "שיווי משקל", "תנע", "momentum", "equilibr",
    ],
    "kinematics": [
        "תנועה", "מהירות", "speed", "velocity", "מרחק", "distance", "זמן", "time",
        "kinemat", "נפילה חופשית", "free fall", "תנועה שווה",
    ],
    "energy": [
        "אנרגיה", "energy", "עבודה", "work", "שימור", "conservation", "אנרגיה קינטית",
        "kinetic", "אנרגיה פוטנציאלית", "potential",
    ],
    "electromagnetism": [
        "אלקטרומגנט", "electromagn", "שדה חשמלי", "electric field", "קולון", "coulomb",
        "זרם", "current", "מתח", "voltage", "אוהם", "ohm", "קבל", "capacitor",
        "מגנט", "magnetic", "שדה מגנטי", "קיר-feoff", "kirchhoff",
    ],
    "waves_optics": [
        "גל", "wave", "תדירות", "frequency", "אורך גל", "wavelength", "אור", "light",
        "אופטיקה", "optic", "שבירה", "refraction", "החזרה", "reflection", "עקיפה", "diffraction",
    ],
    "thermodynamics": [
        "תרמינמיקה", "thermodynam", "חום", "heat", "טמפרטורה", "temperature",
        "גז אידיאלי", "ideal gas", "אנטרופיה", "entropy",
    ],
    "quantum": [
        "מכניקה קוונטית", "quantum", "פוטון", "photon",
        "אפקט פוטואלקטרי", "photoelectric", "דה ברוי", "de broglie",
    ],
}

LEVEL_LABELS = {"high_school": "תיכון", "university": "אוניברסיטה"}


def detect_topic(text: str, topics: dict[str, Any]) -> str | None:
    lowered = text.lower()
    best: str | None = None
    best_score = 0
    for topic_id, topic in topics.items():
        score = 0
        title = topic.get("title", "").lower()
        if title and title in lowered:
            score += 5
        for kw in TOPIC_KEYWORDS.get(topic_id, []):
            if kw.lower() in lowered:
                score += 2
        for word in re.findall(r"[\u0590-\u05ff\w']+", topic.get("description", "")):
            if len(word) >= 4 and word.lower() in lowered:
                score += 1
        if score > best_score:
            best_score = score
            best = topic_id
    return best


def build_hint(topic: dict[str, Any]) -> str:
    tips = topic.get("tips") or []
    formulas = topic.get("formulas") or []
    parts = ["רמז לפני הפתרון המלא:"]
    if formulas:
        f = formulas[0]
        desc = f.get("description", "")
        parts.append(f"שים לב לנוסחה: {f['formula']}" + (f" — {desc}" if desc else ""))
    if tips:
        parts.append("טיפ מהחומר שלך: " + tips[0])
    parts.append("קודם: אילו גדלים פיזיקליים מופיעים בבעיה, ואיזה חוק פיזיקלי רלוונטי כאן?")
    return "\n".join(parts)


def build_solution(problem_text: str, topic: dict[str, Any], level: str) -> dict[str, Any]:
    examples = topic.get("examples") or []
    steps: list[str] = []
    matched_example = None
    problem_words = set(re.findall(r"[\u0590-\u05ff\w']{4,}", problem_text.lower()))
    for ex in examples:
        ex_words = set(re.findall(r"[\u0590-\u05ff\w']{4,}", ex.get("problem", "").lower()))
        if ex_words and len(ex_words & problem_words) >= 2:
            matched_example = ex
            break

    if matched_example:
        steps.append(f"הבעיה מזכירה דוגמה מהחומר שלך: {matched_example['problem']}")
        for i, s in enumerate(matched_example.get("solution_steps", []), 1):
            steps.append(f"שלב {i}: {s}")
        if matched_example.get("teaching_notes"):
            steps.append(f"הערת הוראה: {matched_example['teaching_notes']}")
    else:
        formulas = topic.get("formulas") or []
        steps.append("שלב 1: זהה את הנתונים בבעיה (מסה, מרחק, זמן, כוח וכו').")
        if formulas:
            f = formulas[0]
            desc = f.get("description", "")
            steps.append(f"שלב 2: בחר את הנוסחה המתאימה: {f['formula']}" + (f" ({desc})" if desc else ""))
        else:
            steps.append("שלב 2: בחר את הנוסחה המתאימה לנושא שזוהה.")
        steps.append("שלב 3: הצב את הנתונים בנוסחה וודא שהיחידות תקינות.")
        steps.append("שלב 4: פתור את המשוואה וקבל את התוצאה הסופית.")
        tips = topic.get("tips") or []
        if tips:
            steps.append("שלב 5: שים לב לטיפ מהחומר שלך: " + tips[0])

    return {
        "topic_id": topic.get("id"),
        "topic_title": topic.get("title"),
        "level": level,
        "level_label": LEVEL_LABELS.get(level, level),
        "hint": build_hint(topic),
        "steps": steps,
        "formulas": topic.get("formulas", []),
        "tips": topic.get("tips", []),
    }


def analyze_problem(problem_text: str, knowledge_base: dict[str, Any], level: str = "high_school") -> dict[str, Any]:
    topics = knowledge_base.get("topics", {})
    topic_id = detect_topic(problem_text, topics)
    if not topic_id and topics:
        topic_id = next(iter(topics))
    if not topic_id:
        return {
            "detected": False,
            "message": "לא זוהה נושא. הדבק תחילה חומר הוראה או נסה ניסוח אחר.",
        }
    result = build_solution(problem_text, topics[topic_id], level)
    result["topic_id"] = topic_id
    result["detected"] = True
    return result

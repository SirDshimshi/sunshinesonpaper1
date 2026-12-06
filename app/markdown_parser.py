import re
import uuid
from typing import Any


def _slugify(title: str) -> str:
    slug = re.sub(r"[^\w\s-]", "", title, flags=re.UNICODE).strip().lower()
    slug = re.sub(r"[\s_]+", "-", slug)
    return slug or uuid.uuid4().hex[:8]


def parse_markdown_material(text: str) -> dict[str, Any]:
    if not text or not text.strip():
        raise ValueError("empty_material")

    topic_title = None
    lines = text.splitlines()
    body_lines: list[str] = []
    for line in lines:
        m = re.match(r"^#\s*Topic\s*:\s*(.+)$", line.strip(), flags=re.IGNORECASE)
        if m:
            topic_title = m.group(1).strip()
        else:
            body_lines.append(line)

    if not topic_title:
        m = re.search(r"^#\s+(.+)$", text, flags=re.MULTILINE)
        if not m:
            raise ValueError("missing_topic_header")
        topic_title = m.group(1).strip()

    description_parts: list[str] = []
    formulas: list[dict[str, str]] = []
    examples: list[dict[str, Any]] = []
    tips: list[str] = []
    level = "high_school"

    section = "description"
    current_example: dict[str, Any] | None = None

    def close_example():
        nonlocal current_example
        if current_example is not None:
            current_example["problem"] = current_example["problem"].strip()
            examples.append(current_example)
            current_example = None

    for raw in body_lines:
        stripped = raw.strip()

        m = re.match(r"^##\s*Formula\s*:\s*(.+)$", stripped, flags=re.IGNORECASE)
        if m:
            close_example()
            formulas.append({"formula": m.group(1).strip(), "description": ""})
            section = "formula"
            continue

        if re.match(r"^###\s*Example\s*:\s*Problem$", stripped, flags=re.IGNORECASE):
            close_example()
            current_example = {"problem": "", "solution_steps": [], "teaching_notes": ""}
            section = "example_problem"
            continue

        if re.match(r"^###\s*Tips$", stripped, flags=re.IGNORECASE):
            close_example()
            section = "tips"
            continue

        m = re.match(r"^##\s+(.+)$", stripped)
        if m:
            close_example()
            header = m.group(1).strip().lower()
            if "level" in header or "רמה" in header:
                section = "level"
            else:
                section = "description"
            continue

        if not stripped:
            continue

        if section == "level":
            if "university" in stripped.lower() or "אוניברסיט" in stripped:
                level = "university"
            section = "description"
            continue

        if section == "example_problem" and current_example is not None:
            pm = re.match(r"^Problem\s*:\s*(.*)$", stripped, flags=re.IGNORECASE)
            if pm:
                current_example["problem"] += (" " if current_example["problem"] else "") + pm.group(1).strip()
                continue
            sm = re.match(r"^[-*]\s*(?:Step\s*\d+\s*:\s*)?(.*)$", stripped, flags=re.IGNORECASE)
            if sm:
                step_text = sm.group(1).strip()
                if step_text:
                    current_example["solution_steps"].append(step_text)
                continue
            current_example["problem"] += (" " if current_example["problem"] else "") + stripped
            continue

        if section == "tips":
            tm = re.match(r"^[-*]\s+(.*)$", stripped)
            if tm:
                tips.append(tm.group(1).strip())
            continue

        if section == "formula" and formulas:
            formulas[-1]["description"] = (formulas[-1]["description"] + " " + stripped).strip()
            continue

        description_parts.append(stripped)

    close_example()

    return {
        "id": _slugify(topic_title),
        "title": topic_title,
        "description": "\n".join(description_parts).strip(),
        "formulas": formulas,
        "examples": examples,
        "tips": tips,
        "level": level,
    }


def parse_multiple(text: str) -> list[dict[str, Any]]:
    parts = re.split(r"(?m)^(?=\s*#\s*Topic\s*:)", text)
    topics: list[dict[str, Any]] = []
    for part in parts:
        if not part.strip():
            continue
        try:
            topics.append(parse_markdown_material(part))
        except ValueError:
            continue
    if not topics:
        topics.append(parse_markdown_material(text))
    return topics

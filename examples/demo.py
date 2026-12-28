"""Generate two short, original practice sheets. Run from the repository root."""
import json
import sys
from pathlib import Path

from docx.shared import Pt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from worksheet import audit, blank, question, worksheet


def reading(pairs):
    doc = worksheet("Reading")
    doc.add_heading("Reading Module 1", level=1)
    doc.add_heading("Complete the Words   Questions 1–3", level=2)
    a, b, c = [blank(prefix, word) for prefix, word in pairs]
    para = doc.add_paragraph(
        f"Each spring, students {a} the trees near their school. They record the date "
        f"when the first leaves appear. By comparing notes from several years, they "
        f"can see how the timing {b} as the weather gets {c}."
    )
    para.paragraph_format.line_spacing = 1.3
    doc.add_heading("Read a notice.", level=1)
    doc.add_paragraph("Campus Repair Café").runs[0].bold = True
    para = doc.add_paragraph(
        "On Friday, the repair team will move from the library to Room 204 in "
        "Mason Hall. Bring one item and any spare parts you have. Tools will be "
        "provided. Sessions begin at 2 p.m. and 4 p.m. No reservation is needed."
    )
    para.paragraph_format.space_after = Pt(6)
    question(doc, "Q4. Where will the team work on Friday?", [
        "A. In the library", "B. In Mason Hall", "C. In the bookstore", "D. In the gym"
    ])
    question(doc, "Q5. What will the team supply?", [
        "A. Tools", "B. Spare parts", "C. New items", "D. Reservation forms"
    ])
    return doc


def listening():
    doc = worksheet("Listening")
    doc.add_heading("Listening Module 1", level=1)
    doc.add_heading("Choose the Best Response", level=2)
    question(doc, "Q1. Choose the best response.", [
        "A. The blue cover is mine.", "B. Two hours ago.",
        "C. Sure, I’ll bring it after class.", "D. The café closes early."
    ])
    doc.add_heading("Q2–Q3  Garden Workshop", level=2)
    question(doc, "Q2. Why has the workshop location changed?", [
        "A. More people signed up.", "B. Heavy rain is expected.",
        "C. The garden is being repaired.", "D. The instructor is away."
    ])
    question(doc, "Q3. What should participants bring?", [
        "A. A plant", "B. A pair of gloves", "C. A small shovel", "D. A clean jar"
    ])
    return doc


def main():
    pairs = json.loads((ROOT / "examples" / "pairs.json").read_text(encoding="utf-8"))
    out = ROOT / "output"
    out.mkdir(exist_ok=True)
    for name, doc, check in [
        ("reading", reading(pairs), pairs), ("listening", listening(), None)
    ]:
        path = out / (name + ".docx")
        doc.save(path)
        issues = audit(path, check)
        if issues:
            raise SystemExit("\n".join(issues))
        print("Created:", path)


if __name__ == "__main__":
    main()

# SEE-style letter grading used across Nepali schools.
BANDS = [
    (90, "A+", 4.0, "Outstanding"),
    (80, "A", 3.6, "Excellent"),
    (70, "B+", 3.2, "Very Good"),
    (60, "B", 2.8, "Good"),
    (50, "C+", 2.4, "Satisfactory"),
    (40, "C", 2.0, "Sufficient"),
    (35, "D", 1.6, "Insufficient"),
    (0, "E", 0.0, "Needs Improvement"),
]


def letter_grade(percent):
    for floor, grade, gp, label in BANDS:
        if percent >= floor:
            return {"grade": grade, "gp": gp, "label": label}
    return {"grade": "E", "gp": 0.0, "label": "Needs Improvement"}


def gpa(percent_by_subject):
    total, n = 0.0, 0
    for percent in percent_by_subject.values():
        total += letter_grade(percent)["gp"]
        n += 1
    return round(total / n, 2) if n else 0.0


def is_pass(percent_by_subject, pass_mark=35):
    return all(p >= pass_mark for p in percent_by_subject.values())

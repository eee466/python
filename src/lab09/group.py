import csv
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student


def ensure_storage(path):
    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(STUDENT_FIELDS)

 
def load_students(path):
    ensure_storage(path)
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or list(reader.fieldnames) != list(STUDENT_FIELDS):
            raise ValueError(f"неверный заголовок CSV: {reader.fieldnames}, нужен {','.join(STUDENT_FIELDS)}")

        students = []
        line = 1
        for row in reader:
            line += 1
            if None in row:
                raise ValueError(f"строка {line}: лишние колонки")
            try:
                row["gpa"] = float(row["gpa"])
            except (TypeError, ValueError):
                raise ValueError(f"строка {line}: gpa должно быть числом, получено '{row['gpa']}'")
            try:
                students.append(student_from_dict(row))
            except ValueError as e:
                raise ValueError(f"строка {line}: {e}")
    return students


def save_students(path, students):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        for s in students:
            writer.writerow(s)


def add_student(path, student):
    validate_student(student)
    students = load_students(path)
    for s in students:
        if s["fio"] == student["fio"]:
            raise ValueError(f"студент '{student['fio']}' уже есть в базе")
    students.append(student)
    save_students(path, students)


def list_students(path, sort_by=None):
    students = load_students(path)
    if sort_by is None:
        return students
    if sort_by == "fio":
        return sorted(students, key=lambda s: s["fio"])
    if sort_by == "gpa":
        return sorted(students, key=lambda s: s["gpa"])
    raise ValueError(f"неизвестная сортировка '{sort_by}', можно: fio, gpa")


def find_students(path, substr):
    result = []
    for s in load_students(path):
        if substr.lower() in s["fio"].lower():
            result.append(s)
    return result


def remove_student(path, fio):
    students = load_students(path)
    left = []
    for s in students:
        if s["fio"] != fio:
            left.append(s)
    removed = len(students) - len(left)
    if removed > 0:
        save_students(path, left)
    return removed


def update_student(path, fio, **fields):
    for key in fields:
        if key not in STUDENT_FIELDS:
            raise KeyError(f"неизвестное поле '{key}', можно: {', '.join(STUDENT_FIELDS)}")

    students = load_students(path)
    for i in range(len(students)):
        if students[i]["fio"] == fio:
            new = dict(students[i])
            for key in fields:
                new[key] = fields[key]
            students[i] = student_from_dict(new)
            save_students(path, students)
            return True
    return False


def stats(path):
    students = load_students(path)
    count = len(students)

    if count == 0:
        return {
            "count": 0,
            "min_gpa": None,
            "max_gpa": None,
            "avg_gpa": None,
            "groups": {},
            "top_5_students": [],
        }

    gpas = []
    groups = {}
    for s in students:
        gpas.append(s["gpa"])
        if s["group"] in groups:
            groups[s["group"]] += 1
        else:
            groups[s["group"]] = 1

    best = sorted(students, key=lambda s: s["gpa"], reverse=True)
    top = []
    for s in best[:5]:
        top.append({"fio": s["fio"], "gpa": s["gpa"]})

    return {
        "count": count,
        "min_gpa": min(gpas),
        "max_gpa": max(gpas),
        "avg_gpa": sum(gpas) / count,
        "groups": groups,
        "top_5_students": top,
    }

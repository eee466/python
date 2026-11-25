import json
from pathlib import Path

from src.lab08.models import student_to_dict, student_from_dict, format_student


def students_to_json(students, path):
    """Сохраняет список записей в JSON-файл."""
    data = []
    for s in students:
        data.append(student_to_dict(s))

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path):
    """Читает JSON-массив записей. Политика strict: первая битая запись -> ValueError."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError("JSON должен быть массивом записей")

    students = []
    for i in range(len(data)):
        try:
            students.append(student_from_dict(data[i]))
        except ValueError as e:
            raise ValueError(f"запись №{i + 1}: {e}")
    return students


if __name__ == "__main__":
    students = students_from_json("data/lab08/students_input.json")
    print(f"Прочитано записей: {len(students)}")
    for s in students:
        print(format_student(s))

    students_to_json(students, "data/lab08/students_output.json")
    print("Сохранено: data/lab08/students_output.json")

    print()
    print("Читаем data/lab08/students_bad.json:")
    try:
        students_from_json("data/lab08/students_bad.json")
    except ValueError as e:
        print("Ошибка:", e)

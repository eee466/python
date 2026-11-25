from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def check_fields(fio, birthdate, group, gpa):
    """Проверяет значения полей. При ошибке ValueError."""
    if not isinstance(fio, str) or fio.strip() == "":
        raise ValueError(f"fio: должна быть непустая строка, получено '{fio}'")

    if not isinstance(group, str) or group.strip() == "":
        raise ValueError(f"group: должна быть непустая строка, получено '{group}'")

    if not isinstance(birthdate, str):
        raise ValueError(f"birthdate: должна быть строка YYYY-MM-DD, получено '{birthdate}'")
    try:
        born = date.fromisoformat(birthdate)
    except ValueError:
        raise ValueError(f"birthdate: '{birthdate}' не дата в формате YYYY-MM-DD или такой даты нет")
    if born > date.today():
        raise ValueError(f"birthdate: '{birthdate}' дата в будущем")

    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError(f"gpa: должно быть число, получено '{gpa}'")
    if gpa < 0 or gpa > 5:
        raise ValueError(f"gpa: должно быть от 0 до 5, получено {gpa}")


def make_student(fio, birthdate, group, gpa):
    """Собирает запись студента, проверив каждое поле."""
    check_fields(fio, birthdate, group, gpa)
    return {
        "fio": fio.strip(),
        "birthdate": birthdate,
        "group": group.strip(),
        "gpa": float(gpa),
    }


def validate_student(rec):
    """Проверяет готовую запись: набор ключей и значения. При ошибке ValueError."""
    if not isinstance(rec, dict):
        raise ValueError("запись должна быть словарём")
    if set(rec) != set(STUDENT_FIELDS):
        missing = set(STUDENT_FIELDS) - set(rec)
        extra = set(rec) - set(STUDENT_FIELDS)
        raise ValueError(f"неверный набор ключей: нет {sorted(missing)}, лишние {sorted(extra)}")
    check_fields(rec["fio"], rec["birthdate"], rec["group"], rec["gpa"])


def student_age(rec, today=None):
    """Полных лет на дату today (по умолчанию сегодня)."""
    if today is None:
        today = date.today()
    born = date.fromisoformat(rec["birthdate"])
    age = today.year - born.year
    if today.month < born.month or (today.month == born.month and today.day < born.day):
        age -= 1
    return age


def format_student(rec):
    """Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30"""
    words = rec["fio"].split()
    short = words[0]
    if len(words) > 1:
        short += " "
        for word in words[1:]:
            short += word[0].upper() + "."
    return f"{short} ({rec['group']}), {student_age(rec)} лет, GPA {rec['gpa']:.2f}"


def student_to_dict(rec):
    """Копия записи для сериализации."""
    validate_student(rec)
    return {
        "fio": rec["fio"],
        "birthdate": rec["birthdate"],
        "group": rec["group"],
        "gpa": rec["gpa"],
    }


def student_from_dict(d):
    """Десериализация: берёт ровно нужные ключи, приводит gpa к float, проверяет."""
    if not isinstance(d, dict):
        raise ValueError("запись должна быть словарём")
    for key in STUDENT_FIELDS:
        if key not in d:
            raise ValueError(f"нет поля {key}")
    return make_student(d["fio"], d["birthdate"], d["group"], d["gpa"])


if __name__ == "__main__":
    s = make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)
    print(s)
    print(format_student(s))

    try:
        make_student("Петров Пётр Петрович", "2003-02-30", "БИВТ-26-6-1", 4.0)
    except ValueError as e:
        print("Ошибка:", e)

    try:
        make_student("Петров Пётр Петрович", "2006-01-10", "БИВТ-26-6-1", 7)
    except ValueError as e:
        print("Ошибка:", e)

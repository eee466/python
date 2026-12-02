import argparse
import sys

from src.lab08.models import make_student, format_student
from src.lab09.group import add_student, list_students, find_students, remove_student, update_student, stats


def main():
    parser = argparse.ArgumentParser(description="База студентов в CSV (ЛР9)")
    parser.add_argument("--db", default="data/lab09/students.csv", help="Путь к CSV-файлу")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Добавить студента")
    p_add.add_argument("--fio", required=True, help="ФИО")
    p_add.add_argument("--birthdate", required=True, help="Дата рождения YYYY-MM-DD")
    p_add.add_argument("--group", required=True, help="Группа")
    p_add.add_argument("--gpa", required=True, type=float, help="Средний балл 0..5")

    p_list = sub.add_parser("list", help="Показать всех студентов")
    p_list.add_argument("--sort", choices=["fio", "gpa"], help="Сортировка")

    p_find = sub.add_parser("find", help="Найти по части ФИО")
    p_find.add_argument("--q", required=True, help="Подстрока")

    p_remove = sub.add_parser("remove", help="Удалить по ФИО")
    p_remove.add_argument("--fio", required=True, help="ФИО")

    p_update = sub.add_parser("update", help="Изменить поля студента")
    p_update.add_argument("--fio", required=True, help="ФИО студента, которого меняем")
    p_update.add_argument("--birthdate", help="Новая дата рождения")
    p_update.add_argument("--group", help="Новая группа")
    p_update.add_argument("--gpa", type=float, help="Новый средний балл")

    sub.add_parser("stats", help="Статистика по студентам")

    args = parser.parse_args()

    try:
        if args.command == "add":
            student = make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.db, student)
            print(f"Добавлен: {format_student(student)}")

        elif args.command == "list":
            students = list_students(args.db, args.sort)
            if len(students) == 0:
                print("Список пуст")
            for s in students:
                print(format_student(s))

        elif args.command == "find":
            students = find_students(args.db, args.q)
            if len(students) == 0:
                print("Ничего не найдено")
            for s in students:
                print(format_student(s))

        elif args.command == "remove":
            n = remove_student(args.db, args.fio)
            print(f"Удалено записей: {n}")

        elif args.command == "update":
            fields = {}
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            if args.group is not None:
                fields["group"] = args.group
            if args.gpa is not None:
                fields["gpa"] = args.gpa
            if len(fields) == 0:
                parser.error("укажите хотя бы одно поле: --birthdate, --group или --gpa")

            if update_student(args.db, args.fio, **fields):
                print(f"Обновлён: {args.fio}")
            else:
                print(f"Ошибка: студент '{args.fio}' не найден", file=sys.stderr)
                sys.exit(1)

        elif args.command == "stats":
            st = stats(args.db)
            print(f"Всего студентов: {st['count']}")
            if st["count"] > 0:
                print(f"Минимальный GPA: {st['min_gpa']:.2f}")
                print(f"Максимальный GPA: {st['max_gpa']:.2f}")
                print(f"Средний GPA: {st['avg_gpa']:.2f}")
                print("По группам:")
                for group in st["groups"]:
                    print(f"{group}: {st['groups'][group]}")
                print("Топ-5 по GPA:")
                for s in st["top_5_students"]:
                    print(f"{s['fio']} — {s['gpa']:.2f}")

    except (ValueError, KeyError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

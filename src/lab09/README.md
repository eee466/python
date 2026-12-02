# Лабораторная работа 9

## Формат хранилища

База студентов хранится в CSV-файле data/lab09/students.csv. Первая строка заголовок fio,birthdate,group,gpa, дальше по одной строке на студента. Запись студента это словарь из ЛР8 с ключами из STUDENT_FIELDS

```csv
fio,birthdate,group,gpa
Иванов Иван Иванович,2007-05-14,БИВТ-26-6-1,4.3
```

Все функции получают путь к файлу первым аргументом path, это общее состояние для всех функций. Изменяющие функции (add, remove, update) работают по схеме загрузить → изменить → сохранить, потому что CSV не умеет менять одну строку на месте, файл каждый раз перезаписывается целиком. Читающие функции (list, find, stats) файл не меняют

Из CSV все значения приходят строками, поэтому перед student_from_dict gpa переводится в float, иначе сравнение и сортировка по gpa работали бы как у строк ("4.3" > "10.0")


## Задание A. Функции хранилища и CRUD (group.py)

### Функция ensure_storage

Если файла нет, создает недостающие папки через mkdir(parents=True, exist_ok=True) и создает файл с одной строкой-заголовком fio,birthdate,group,gpa

### Функция load_students

Читает весь файл через csv.DictReader. Сначала проверяет заголовок: если файл пустой (fieldnames равно None) или заголовок не совпадает с STUDENT_FIELDS, выдает ValueError. Потом идет по строкам, если в строке лишние значения (в словаре появляется ключ None), выдает ValueError, переводит gpa в float и прогоняет строку через student_from_dict из ЛР8, которая проверяет дату, группу и диапазон gpa. В сообщении об ошибке указан номер строки файла. Возвращает список проверенных записей

### Функция save_students

Перезаписывает файл целиком через csv.DictWriter с fieldnames=STUDENT_FIELDS, encoding="utf-8" и newline="", сначала пишет заголовок, потом все записи

### Функция add_student

Проверяет запись через validate_student, загружает список, проверяет что студента с таким fio еще нет (запрет дубликатов ★, иначе ValueError), добавляет запись в конец и сохраняет

### Функция list_students

Возвращает всех студентов, sort_by может быть None (как в файле), "fio" (по ФИО) или "gpa" (по возрастанию gpa), сортировка через sorted с key=lambda. Неизвестное значение sort_by дает ValueError

### Функция find_students

Возвращает всех студентов, у которых substr входит в fio без учета регистра, обе строки приводятся к нижнему регистру через lower()

### Функция remove_student

Оставляет в новом списке всех студентов с другим fio, то есть удаляет все записи с таким fio, возвращает сколько удалено (разница длин списков). Файл перезаписывается только если что-то удалили

### Функция update_student

Принимает новые значения через **fields, сначала проверяет что все ключи есть в STUDENT_FIELDS, иначе KeyError. Ищет первую запись с таким fio, делает ее копию, меняет в копии нужные поля и проверяет результат через student_from_dict, если запись правильная, заменяет ее в списке и сохраняет файл. Возвращает True если запись нашли, False если нет

### Функция stats ★

Аналитика по базе, возвращает словарь с количеством студентов count, минимальным, максимальным и средним gpa, словарем groups (группа → сколько в ней студентов) и списком top_5_students из пяти студентов с самым большим gpa (sorted с reverse=True и срез [:5]). Для пустой базы count = 0, gpa равны None, groups и top_5_students пустые

![group.py часть 1](../../images/lab09/code/group_1.png)

![group.py часть 2](../../images/lab09/code/group_2.png)

![group.py часть 3](../../images/lab09/code/group_3.png)

![group.py часть 4](../../images/lab09/code/group_4.png)


## Задание B. CLI (cli_students.py)

Консольная утилита на argparse с подкомандами, по аналогии с ЛР6. Общий параметр --db задает путь к базе, по умолчанию data/lab09/students.csv, пишется до подкоманды

| Подкоманда | Параметры | Что делает |
|---|---|---|
| add | --fio, --birthdate, --group, --gpa (все обязательные) | собирает запись через make_student и добавляет через add_student |
| list | --sort fio или gpa (необязательный) | выводит всех студентов через format_student |
| find | --q (обязательный) | поиск по подстроке в ФИО |
| remove | --fio (обязательный) | удаляет записи, печатает сколько удалено |
| update | --fio (обязательный), --birthdate, --group, --gpa (необязательные) | меняет поля записи, если не передано ни одного поля, ошибка argparse |
| stats ★ | нет | выводит статистику из функции stats |

Ошибки валидации (ValueError и KeyError) перехватываются в try/except и выводятся понятным текстом в stderr, программа завершается с кодом 1. Если студент для update не найден, тоже ошибка в stderr и код 1. Ошибки самих аргументов (нет обязательного параметра, неверное значение --sort) обрабатывает argparse, код 2

![cli_students.py часть 1](../../images/lab09/code/cli_1.png)

![cli_students.py часть 2](../../images/lab09/code/cli_2.png)

![cli_students.py часть 3](../../images/lab09/code/cli_3.png)

### Команда запуска

Запуск выполняется из корня проекта:

```
python -m src.lab09.cli_students list --sort gpa
python -m src.lab09.cli_students --db data/lab09/other.csv list
```


## Сценарий работы

### База до запуска: data/lab09/students.csv

```csv
fio,birthdate,group,gpa
Иванов Иван Иванович,2007-05-14,БИВТ-26-6-1,4.3
Смирнова Анна Сергеевна,2006-11-02,БИВТ-26-6-2,5.0
Кузнецов Дмитрий Олегович,2007-09-20,БИВТ-26-6-3,3.75
```

### 1. Вывод списка без сортировки

```
python -m src.lab09.cli_students list
```

![list](../../images/lab09/result/list.png)

### 2. Добавление студента

```
python -m src.lab09.cli_students add --fio "Попова Мария Андреевна" --birthdate 2005-02-28 --group БИВТ-26-6-1 --gpa 4
```

![add](../../images/lab09/result/add.png)

### 3. Вывод списка с сортировкой по gpa

```
python -m src.lab09.cli_students list --sort gpa
```

![list --sort gpa](../../images/lab09/result/list_sort.png)

### 4. Поиск по подстроке

```
python -m src.lab09.cli_students find --q иван
```

Поиск без учета регистра, поэтому иван находит Иванов Иван Иванович

![find](../../images/lab09/result/find.png)

### 5. Обновление gpa

```
python -m src.lab09.cli_students update --fio "Иванов Иван Иванович" --gpa 4.8
```

![update](../../images/lab09/result/update.png)

### 6. Удаление студента

```
python -m src.lab09.cli_students remove --fio "Кузнецов Дмитрий Олегович"
```

![remove](../../images/lab09/result/remove.png)

### 7. Ошибка при неверном gpa

```
python -m src.lab09.cli_students add --fio "Петров Пётр" --birthdate 2006-01-10 --group БИВТ-26-6-1 --gpa 7
```

gpa должен быть от 0 до 5, make_student выдает ValueError, сообщение выводится в stderr, запись в базу не попадает

![ошибка gpa](../../images/lab09/result/error_gpa.png)

### 8. Статистика ★

```
python -m src.lab09.cli_students stats
```

![stats](../../images/lab09/result/stats.png)

### Весь сценарий подряд

![сценарий](../../images/lab09/result/scenario.png)

### Итоговый data/lab09/students.csv

```csv
fio,birthdate,group,gpa
Иванов Иван Иванович,2007-05-14,БИВТ-26-6-1,4.8
Смирнова Анна Сергеевна,2006-11-02,БИВТ-26-6-2,5.0
Попова Мария Андреевна,2005-02-28,БИВТ-26-6-1,4.0
```

Попова добавлена, у Иванова gpa стал 4.8, Кузнецов удален, Петров с gpa = 7 не добавился. Целый gpa 4 сохранился как 4.0, потому что make_student приводит gpa к float

import timeit
from collections import deque

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend


def list_pop_left(n):
    lst = list(range(n))
    for i in range(n):
        lst.pop(0)


def deque_pop_left(n):
    dq = deque(range(n))
    for i in range(n):
        dq.popleft()


def list_insert_front(n):
    lst = []
    for i in range(n):
        lst.insert(0, i)


def ll_insert_front(n):
    head = None
    for i in range(n):
        head = ll_prepend(head, i)


def measure(fn, n):
    return timeit.timeit(lambda: fn(n), number=1)


def main():
    rows = []
    for n in (10000, 100000):
        t_list = measure(list_pop_left, n)
        t_fast = measure(deque_pop_left, n)
        rows.append(("queue: pop(0) / popleft", n, f"{t_list:.6f}", f"{t_fast:.6f}", f"{t_list / t_fast:.1f}"))

        t_list = measure(list_insert_front, n)
        t_fast = measure(ll_insert_front, n)
        rows.append(("prepend: insert(0) / ll_prepend", n, f"{t_list:.6f}", f"{t_fast:.6f}", f"{t_list / t_fast:.1f}"))

    print(f"{'операция':<34}{'n':>8}{'list':>12}{'deque/ll':>12}{'раз':>8}")
    print("-" * 74)
    for op, n, t_list, t_fast, ratio in rows:
        print(f"{op:<34}{n:>8}{t_list:>12}{t_fast:>12}{ratio:>8}")

    write_csv(rows, "data/lab10/bench.csv", header=("operation", "n", "list", "deque_or_ll", "ratio"))
    print("\nСохранено: data/lab10/bench.csv")


if __name__ == "__main__":
    main()

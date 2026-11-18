import random
import timeit

from src.lab04.io_txt_csv import write_csv
from src.lab07.search import linear_search, binary_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort

LIMIT = 10000


def bench_sorts(n):
    rows = []
    data = []
    for k in range(n):
        data.append(random.randint(-1000000, 1000000))

    t = timeit.timeit(lambda: sorted(data), number=1)
    rows.append(("sort", n, "sorted", f"{t:.6f}"))

    for fn in (bubble_sort, insertion_sort, selection_sort):
        if n > LIMIT:
            rows.append(("sort", n, fn.__name__, "> 60"))
        else:
            t = timeit.timeit(lambda: fn(data), number=1)
            rows.append(("sort", n, fn.__name__, f"{t:.6f}"))
    return rows


def run_linear(data, queries):
    for x in queries:
        linear_search(data, x)


def run_binary(sorted_data, queries):
    for x in queries:
        binary_search(sorted_data, x)


def bench_search():
    rows = []
    n = 100000
    data = []
    for k in range(n):
        data.append(random.randint(0, 1000000))
    queries = []
    for k in range(10000):
        queries.append(random.choice(data))

    t = timeit.timeit(lambda: run_linear(data, queries), number=1)
    rows.append(("search", n, "linear_search", f"{t:.6f}"))

    t = timeit.timeit(lambda: sorted(data), number=1)
    rows.append(("search", n, "sort_for_binary", f"{t:.6f}"))

    sorted_data = sorted(data)
    t = timeit.timeit(lambda: run_binary(sorted_data, queries), number=1)
    rows.append(("search", n, "binary_search", f"{t:.6f}"))
    return rows


def bench_two_sum(n):
    rows = []
    data = []
    for x in random.sample(range(1000000), n - 1):
        data.append(2 * x)
    data.append(2 * random.randint(0, 1000000) + 1)
    target = data[-2] + data[-1]

    for fn in (two_sum_brute, two_sum_fast):
        t = timeit.timeit(lambda: fn(data, target), number=1)
        rows.append(("two_sum", n, fn.__name__, f"{t:.6f}"))
    return rows


def main():
    random.seed(42)
    rows = []
    for n in (1000, 10000, 100000):
        rows += bench_sorts(n)
    rows += bench_search()
    for n in (1000, 10000):
        rows += bench_two_sum(n)

    print(f"{'task':<10}{'n':>10}  {'impl':<18}{'seconds':>12}")
    print("-" * 52)
    for task, n, impl, sec in rows:
        print(f"{task:<10}{n:>10}  {impl:<18}{sec:>12}")

    write_csv(rows, "data/lab07/bench.csv", header=("task", "n", "impl", "seconds"))
    print("\nСохранено: data/lab07/bench.csv")


if __name__ == "__main__":
    main()

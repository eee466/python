import random

from src.lab07.search import linear_search, binary_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort

checks = 0  


def random_list():
    """Случайный список длиной 0..50, значения -100..100, с повторами."""
    n = random.randint(0, 50)
    nums = []
    for k in range(n):
        nums.append(random.randint(-100, 100))
    return nums


def check_sorting(fn, trials=100):
    global checks
    for t in range(trials):
        nums = random_list()
        original = list(nums)
        result = fn(nums)
        assert result == sorted(nums), f"{fn.__name__} ошиблась на {nums}: {result}"
        assert nums == original, f"{fn.__name__} изменила исходный список"
        checks += 1


def check_search(trials=100):
    global checks
    for t in range(trials):
        nums = random_list()
        targets = list(nums[:5])
        for k in range(5):
            targets.append(random.randint(-150, 150))

        for x in targets:
            try:
                expected = nums.index(x)
            except ValueError:
                expected = -1
            result = linear_search(nums, x)
            assert result == expected, f"linear_search ошиблась на {nums}, x={x}: {result}"
            checks += 1

        sorted_nums = sorted(nums)
        if sorted_nums:
            targets += [sorted_nums[0], sorted_nums[-1]]  
        for x in targets:
            result = binary_search(sorted_nums, x)
            if x in sorted_nums:
                assert result != -1 and sorted_nums[result] == x, \
                    f"binary_search не нашла {x} в {sorted_nums}: {result}"
            else:
                assert result == -1, f"binary_search нашла несуществующий {x} в {sorted_nums}: {result}"
            checks += 1


def check_pair(nums, target, pair, name):
    """Пара должна быть (i, j), i < j, с нужной суммой."""
    i, j = pair
    assert i < j, f"{name}: i >= j в паре {pair} на {nums}"
    assert nums[i] + nums[j] == target, f"{name}: неверная сумма {pair} на {nums}, target={target}"


def check_two_sum(trials=100):
    global checks
    for t in range(trials):
        nums = random_list()
        target = random.randint(-200, 200)
        brute = two_sum_brute(nums, target)
        fast = two_sum_fast(nums, target)

        if brute is None or fast is None:
            assert brute is None and fast is None, \
                f"two_sum разошлись на {nums}, target={target}: {brute} и {fast}"
        else:
            check_pair(nums, target, brute, "two_sum_brute")
            check_pair(nums, target, fast, "two_sum_fast")
        checks += 1


if __name__ == "__main__":
    random.seed(42)
    for fn in (bubble_sort, insertion_sort, selection_sort):
        check_sorting(fn)
    check_search()
    check_two_sum()
    print(f"OK: {checks} проверок")

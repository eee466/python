from collections import deque


def stack_push(st, item):
    st.append(item)


def stack_pop(st):
    if not st:
        raise IndexError("stack_pop: стек пуст, снимать нечего")
    return st.pop()


def stack_peek(st):
    if not st:
        return None
    return st[-1]


def stack_is_empty(st):
    return len(st) == 0


def queue_enqueue(q, item):
    q.append(item)


def queue_dequeue(q):
    if not q:
        raise IndexError("queue_dequeue: очередь пуста, брать нечего")
    return q.popleft()


def queue_peek(q):
    if not q:
        return None
    return q[0]


def queue_is_empty(q):
    return len(q) == 0


PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(s):
    st = []
    for ch in s:
        if ch in "([{":
            stack_push(st, ch)
        elif ch in PAIRS:
            if stack_is_empty(st) or stack_pop(st) != PAIRS[ch]:
                return False
    return stack_is_empty(st)


def rpn(expr):
    st = []
    for token in expr.split():
        if token in ("+", "-", "*", "/"):
            if len(st) < 2:
                raise ValueError(f"rpn: для '{token}' нужно два числа")
            b = stack_pop(st)
            a = stack_pop(st)
            if token == "+":
                stack_push(st, a + b)
            elif token == "-":
                stack_push(st, a - b)
            elif token == "*":
                stack_push(st, a * b)
            else:
                if b == 0:
                    raise ZeroDivisionError("rpn: деление на ноль")
                stack_push(st, a / b)
        else:
            try:
                stack_push(st, float(token))
            except ValueError:
                raise ValueError(f"rpn: неизвестный токен '{token}'")
    if len(st) != 1:
        raise ValueError("rpn: неверное выражение")
    return stack_pop(st)


def main():
    st = []
    stack_push(st, 1)
    stack_push(st, 2)
    stack_push(st, 3)
    print("Стек:", st)
    print("stack_peek:", stack_peek(st))
    print("stack_pop:", stack_pop(st))
    print("Стек после pop:", st)
    print("stack_is_empty:", stack_is_empty(st))

    q = deque()
    queue_enqueue(q, "a")
    queue_enqueue(q, "b")
    queue_enqueue(q, "c")
    print("\nОчередь:", list(q))
    print("queue_peek:", queue_peek(q))
    print("queue_dequeue:", queue_dequeue(q))
    print("Очередь после dequeue:", list(q))
    print("queue_is_empty:", queue_is_empty(q))

    print()
    for s in ("([]{})", "([)]", "((", ""):
        print(f"is_balanced({s!r}) = {is_balanced(s)}")

    print()
    try:
        stack_pop([])
    except IndexError as e:
        print("Ошибка:", e)
    try:
        queue_dequeue(deque())
    except IndexError as e:
        print("Ошибка:", e)

    print()
    for expr in ("3 4 + 2 *", "5 1 2 + 4 * + 3 -", "10 4 /"):
        print(f"rpn({expr!r}) = {rpn(expr)}")


if __name__ == "__main__":
    main()

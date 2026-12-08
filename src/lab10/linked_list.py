class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def ll_from_list(values):
    head = None
    i = len(values) - 1
    while i >= 0:
        head = Node(values[i], head)
        i -= 1
    return head


def ll_to_list(head):
    result = []
    cur = head
    while cur is not None:
        result.append(cur.value)
        cur = cur.next
    return result


def ll_length(head):
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count


def ll_prepend(head, value):
    return Node(value, head)


def ll_append(head, value):
    new = Node(value)
    if head is None:
        return new
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = new
    return head


def ll_insert(head, idx, value):
    if idx < 0 or idx > ll_length(head):
        raise IndexError(f"ll_insert: индекс {idx} вне диапазона [0, {ll_length(head)}]")
    if idx == 0:
        return ll_prepend(head, value)
    cur = head
    for i in range(idx - 1):
        cur = cur.next
    cur.next = Node(value, cur.next)
    return head


def ll_remove(head, value):
    if head is None:
        raise ValueError(f"ll_remove: значения {value!r} нет в списке")
    if head.value == value:
        return head.next
    cur = head
    while cur.next is not None:
        if cur.next.value == value:
            cur.next = cur.next.next
            return head
        cur = cur.next
    raise ValueError(f"ll_remove: значения {value!r} нет в списке")


def ll_reverse(head):
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def ll_repr(head):
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)


def ll_middle(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


def ll_has_cycle(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


class DoublyNode:
    def __init__(self, value, prev=None, next=None):
        self.value = value
        self.prev = prev
        self.next = next


def dll_append(head, value):
    new = DoublyNode(value)
    if head is None:
        return new
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = new
    new.prev = cur
    return head


def dll_from_list(values):
    head = None
    for v in values:
        head = dll_append(head, v)
    return head


def dll_repr(head):
    if head is None:
        return "None"
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    return "None <- " + " <-> ".join(parts) + " -> None"


def main():
    head = ll_from_list([1, 2, 3])
    print("ll_from_list([1, 2, 3]):", ll_repr(head))
    print("ll_to_list:", ll_to_list(head))
    print("ll_length:", ll_length(head))

    head = ll_prepend(head, 0)
    print("ll_prepend(0):", ll_repr(head))
    head = ll_append(head, 4)
    print("ll_append(4):", ll_repr(head))
    head = ll_insert(head, 2, 99)
    print("ll_insert(2, 99):", ll_repr(head))
    head = ll_remove(head, 99)
    print("ll_remove(99):", ll_repr(head))

    print("\nДо ll_reverse:   ", ll_repr(head))
    head = ll_reverse(head)
    print("После ll_reverse:", ll_repr(head))

    print("\nПустой список:", ll_repr(ll_from_list([])))
    try:
        ll_insert(head, 10, 5)
    except IndexError as e:
        print("Ошибка:", e)
    try:
        ll_remove(head, 42)
    except ValueError as e:
        print("Ошибка:", e)

    print("\nll_middle([1..5]):", ll_middle(ll_from_list([1, 2, 3, 4, 5])).value)
    print("ll_middle([1..4]):", ll_middle(ll_from_list([1, 2, 3, 4])).value)
    cyc = ll_from_list([1, 2, 3, 4])
    print("ll_has_cycle без цикла:", ll_has_cycle(cyc))
    cyc.next.next.next.next = cyc.next
    print("ll_has_cycle с циклом:", ll_has_cycle(cyc))

    print("\ndll_repr:", dll_repr(dll_from_list(["A", "B", "C"])))


if __name__ == "__main__":
    main()

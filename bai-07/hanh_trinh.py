"""Nghiệp vụ hành trình nhiều chặng của Vietnam Airlines: đảo chiều hành trình để tạo chuyến về.

Hành trình là danh sách liên kết đơn có head (sân bay đi), tail (sân bay đến cuối). Mỗi node giữ mã sân bay 3 chữ cái.
Không dùng list Python để lưu hành trình.
"""
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Route:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def add_last(self, value):
        """Có sẵn. Thêm value sau tail."""
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def to_text(self):
        """Có sẵn. Chuỗi dạng "HAN -> DAD -> None"."""
        parts, current = [], self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])


def make_route():
    """Có sẵn. Hành trình mẫu."""
    route = Route()
    for code in ["HAN", "DAD", "SGN", "PQC"]:
        route.add_last(code)
    return route


def make_big_route(n):
    """Có sẵn. Hành trình giả lập n điểm."""
    route = Route()
    for k in range(n):
        route.add_last(k)
    return route


def add_airport(route, text):
    """Thêm sân bay vào cuối: mã 3 chữ cái (viết hoa, bỏ khoảng trắng). Lỗi: "Mã sân bay phải gồm 3 chữ cái",
    "Sân bay trùng với điểm cuối hành trình". Trả về mã đã thêm."""
    code = text.strip().upper()
    if len(code) != 3 or not ("A" <= code[0] <= "Z" and "A" <= code[1] <= "Z" and "A" <= code[2] <= "Z"):
        raise ValueError("Mã sân bay phải gồm 3 chữ cái")
    if route.tail is not None and route.tail.value == code:
        raise ValueError("Sân bay trùng với điểm cuối hành trình")
    route.add_last(code)
    return code


def reverse_v1(route):
    """Giải pháp 1. Đảo chiều hành trình ngay trên route: không tạo node mới, không dùng list; head, tail đúng sau khi đảo."""
    if route.head is None or route.head.next is None:
        return
    new_head = None
    new_tail = None
    while route.head is not None:
        if route.head.next is None:
            node = route.head
            route.head = None
            route.tail = None
        else:
            prev = route.head
            while prev.next is not route.tail:
                prev = prev.next
            node = route.tail
            prev.next = None
            route.tail = prev
        if new_head is None:
            new_head = node
        else:
            new_tail.next = node
        new_tail = node
    route.head = new_head
    route.tail = new_tail


def reverse_v2(route):
    """Giải pháp 2: cùng kết quả, cách làm khác, nhanh hơn rõ rệt; 200.000 điểm trong 1 giây. Cùng các ràng buộc."""
    if route.head is None or route.head.next is None:
        return
    old_head = route.head
    prev = None
    curr = route.head
    while curr is not None:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    route.head = prev
    route.tail = old_head


def benchmark(sizes, number=1):
    """Với từng n: đo (ms) mỗi giải pháp trên một make_big_route(n) mới (thời gian tạo không tính). Trả về list bộ (n, ms 1, ms 2)."""
    results = []
    for n in sizes:
        t1 = timeit.timeit(
            stmt="reverse_v1(r)",
            setup="r = make_big_route(n)",
            globals={"reverse_v1": reverse_v1, "make_big_route": make_big_route, "n": n},
            number=number,
        ) * 1000 / number
        t2 = timeit.timeit(
            stmt="reverse_v2(r)",
            setup="r = make_big_route(n)",
            globals={"reverse_v2": reverse_v2, "make_big_route": make_big_route, "n": n},
            number=number,
        ) * 1000 / number
        results.append((n, t1, t2))
    return results

"""Nghiệp vụ lịch sử xem của ứng dụng Galaxy Play.

Lịch sử là danh sách liên kết đôi: head là mục xem cũ nhất, tail là mục vừa xem.
Giữ tối đa MAX_ITEMS mục.
Không dùng list Python để lưu lịch sử.
"""

MAX_ITEMS = 6
EMPTY_MESSAGE = "danh sách rỗng, không có phần tử để xóa"


class DNode:
    def __init__(self, value, prev=None, next=None):
        self.value = value
        self.prev = prev
        self.next = next


class WatchHistory:
    """Danh sách liên kết đôi có head, tail và size."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def to_text(self):
        """Duyệt xuôi từ head."""
        parts, current = [], self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def to_text_backward(self):
        """Duyệt ngược từ tail theo prev."""
        parts, current = [], self.tail
        while current is not None:
            parts.append(str(current.value))
            current = current.prev
        return " -> ".join(parts + ["None"])

    def add_first(self, value):
        """Thêm value vào đầu danh sách."""
        node = DNode(value, None, self.head)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.head.prev = node
            self.head = node

        self.size += 1

    def add_last(self, value):
        """Thêm value vào cuối danh sách."""
        node = DNode(value, self.tail, None)

        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

        self.size += 1

    def remove_first(self):
        """Xóa node đầu và trả về giá trị."""
        if self.head is None:
            raise IndexError(EMPTY_MESSAGE)

        value = self.head.value
        self.head = self.head.next

        if self.head is None:
            self.tail = None
        else:
            self.head.prev = None

        self.size -= 1
        return value

    def remove_last(self):
        """Xóa node cuối và trả về giá trị."""
        if self.tail is None:
            raise IndexError(EMPTY_MESSAGE)

        value = self.tail.value
        self.tail = self.tail.prev

        if self.tail is None:
            self.head = None
        else:
            self.tail.next = None

        self.size -= 1
        return value


def make_history():
    """Có sẵn. Lịch sử mẫu, cũ nhất trước."""
    history = WatchHistory()
    for title in [
        "Hành trình biển xanh",
        "Bếp nhà mình tập 3",
        "Trận cầu đỉnh cao",
        "Hoạt hình Thỏ con"
    ]:
        history.add_last(title)
    return history


def check_title(text):
    """Kiểm tra và chuẩn hóa tên phim."""
    if not isinstance(text, str):
        raise ValueError("Tên phim phải có từ 1 đến 40 ký tự")

    text = text.strip()

    if len(text) < 1 or len(text) > 40:
        raise ValueError("Tên phim phải có từ 1 đến 40 ký tự")

    return text


def watch(history, text):
    """Ghi phim vừa xem vào cuối lịch sử."""
    title = check_title(text)

    history.add_last(title)

    removed = None
    if history.size > MAX_ITEMS:
        removed = history.remove_first()

    return title, removed


def undo_last(history):
    """Xóa mục vừa xem."""
    if history.size == 0:
        raise ValueError("Lịch sử xem đang trống")

    return history.remove_last()


def import_old(history, text):
    """Nhập mục cũ vào đầu lịch sử."""
    title = check_title(text)

    if history.size >= MAX_ITEMS:
        raise ValueError("Lịch sử đã đủ 6 mục, không nhập thêm mục cũ")

    history.add_first(title)
    return title

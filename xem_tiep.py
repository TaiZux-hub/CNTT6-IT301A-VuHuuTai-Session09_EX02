"""Module quản lý hàng Xem tiếp bằng danh sách liên kết đơn."""


class Node:
    """Một node lưu tên chương trình và liên kết đến node kế tiếp."""

    def __init__(self, data):
        self.data = data
        self.next = None


class ContinueList:
    """Danh sách Xem tiếp có tối đa max_size chương trình."""

    def __init__(self, max_size=5):
        self.head = None
        self.tail = None
        self.max_size = max_size
        self.size = 0

    def to_text(self):
        """Trả về chuỗi biểu diễn danh sách, kết thúc bằng None."""
        current = self.head
        values = []
        while current is not None:
            values.append(str(current.data))
            current = current.next
        values.append("None")
        return " -> ".join(values)

    def count(self):
        """Trả về số chương trình hiện có."""
        return self.size

    def find(self, name):
        """Tìm node theo tên; trả về (node, node đứng trước)."""
        previous = None
        current = self.head
        while current is not None:
            if current.data == name:
                return current, previous
            previous = current
            current = current.next
        return None, None

    def add_first(self, name):
        """Thêm node vào đầu; nếu danh sách rỗng thì cập nhật cả head và tail."""
        node = Node(name)
        node.next = self.head
        self.head = node
        if self.tail is None:
            self.tail = node
        self.size += 1
        return node

    def remove(self, name):
        """Xóa node có tên tương ứng; trả về True nếu xóa được."""
        current, previous = self.find(name)
        if current is None:
            return False

        if previous is None:  # Xóa head
            self.head = current.next
        else:
            previous.next = current.next

        if current is self.tail:  # Xóa tail
            self.tail = previous

        if self.head is None:  # Xóa node cuối cùng
            self.tail = None

        current.next = None
        self.size -= 1
        return True

    def watch(self, name):
        """Mở chương trình: chuyển lên đầu hoặc thêm mới, giới hạn tối đa."""
        node, previous = self.find(name)

        if node is not None:
            if node is self.head:
                return None  # Đã ở đầu, không tạo bản trùng.
            if previous is not None:
                previous.next = node.next
            if node is self.tail:
                self.tail = previous
            node.next = self.head
            self.head = node
            return None

        self.add_first(name)
        if self.size > self.max_size:
            oldest_name = self.tail.data
            self.remove(oldest_name)
            return oldest_name
        return None

    def get_next(self):
        """Lấy tên chương trình ở đầu danh sách; None nếu danh sách rỗng."""
        if self.head is None:
            return None
        return self.head.data

    def mark_finished(self, name):
        """Đánh dấu đã xem xong bằng cách xóa chương trình khỏi danh sách."""
        return self.remove(name)


def make_list():
    """Tạo danh sách mẫu gồm bốn chương trình theo đúng thứ tự đề bài."""
    continue_list = ContinueList()
    continue_list.add_first("Phim tối thứ Bảy")
    continue_list.add_first("Thời sự 19h")
    continue_list.add_first("V-League vòng 5")
    continue_list.add_first("Cà phê sáng")
    return continue_list

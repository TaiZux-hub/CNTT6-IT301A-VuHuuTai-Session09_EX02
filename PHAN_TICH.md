# PHÂN TÍCH — FPT Play Continue Watching CLI

## 1. Cấu trúc dữ liệu

Sử dụng danh sách liên kết đơn. Mỗi `Node` chứa:
- `data`: tên chương trình.
- `next`: tham chiếu đến node kế tiếp.

`ContinueList` quản lý:
- `head`: node đầu tiên (chương trình được mở gần nhất).
- `tail`: node cuối cùng (chương trình lâu không mở nhất).
- `size`: số node hiện có.
- `max_size = 5`: giới hạn số chương trình.

Không dùng list Python để lưu danh sách. List tạm trong `to_text()` chỉ dùng để ghép chuỗi hiển thị, không tham gia lưu trữ hay quản lý danh sách.

## 2. Input / Output theo chức năng

| Chức năng | Input | Output khi thành công | Trường hợp biên |
|---|---|---|---|
| Xem danh sách | Không | Chuỗi `A -> B -> None` và `Có n chương trình` | Rỗng: `None`, số lượng 0 |
| Mở chương trình | Tên 1–40 ký tự | Chuyển node lên đầu hoặc thêm node mới; in `Đang xem: <tên>.` | Tên trống/quá 40 ký tự: báo lỗi; mở lại head: không nhân đôi; mở lại tail: cập nhật tail; thêm chương trình thứ sáu: bỏ tail cũ |
| Xem tiếp | Không | Tên ở head | Rỗng: báo danh sách trống |
| Đánh dấu đã xem xong | Tên chương trình | Xóa node khỏi danh sách | Tên không tồn tại: báo không tìm thấy; xóa node duy nhất: head và tail về None |
| Thoát | Lựa chọn 5 | Thông báo thoát và kết thúc | Không có |

Các thông báo lỗi trong `main.py` được thống nhất như sau:
- `Tên chương trình không được để trống và không quá 40 ký tự.`
- `Danh sách Xem tiếp đang trống.`
- `Không tìm thấy chương trình trong danh sách Xem tiếp.`
- `Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.`

## 3. Luồng chương trình

1. Gọi `make_list()` để tạo bốn chương trình mẫu.
2. In menu.
3. Nhận lựa chọn:
   - `1`: in `to_text()` và số node.
   - `2`: nhận tên, kiểm tra hợp lệ, gọi `watch(name)`.
   - `3`: gọi `get_next()` và hiển thị node đầu.
   - `4`: nhận tên, kiểm tra hợp lệ, gọi `mark_finished(name)`.
   - `5`: thoát vòng lặp.
   - Khác các lựa chọn trên: in thông báo lỗi và tiếp tục.
4. Sau mỗi thao tác chưa thoát, in lại `[menu chính]`.

Các phương thức nghiệp vụ trong `xem_tiep.py` không gọi `input()` hoặc `print()`.

## 4. Sơ đồ con trỏ

Ký hiệu `A → B` là liên kết `next`. `H` là head, `T` là tail.

### 4.1. Trước khi mở lại chương trình ở cuối

Danh sách: A → B → C → D

```text
H
|
v
[A] -> [B] -> [C] -> [D] -> None
                    ^      ^
                    |      |
                    +------T
```

### 4.2. Sau khi mở lại D

Tìm được D và node đứng trước là C. Thực hiện:
1. `C.next = D.next` (tách D khỏi cuối).
2. `tail = C`.
3. `D.next = head`.
4. `head = D`.

```text
H
|
v
[D] -> [A] -> [B] -> [C] -> None
                         ^
                         |
                         T
```

Node D được tái sử dụng, không tạo node trùng.

### 4.3. Khi thêm chương trình thứ sáu

Giả sử danh sách đã đủ 5: A → B → C → D → E. Thêm F vào đầu, sau đó xóa E ở tail.

```text
Trước:
H                              T
|                              |
v                              v
[A] -> [B] -> [C] -> [D] -> [E] -> None

Sau khi thêm F:
H                                      T
|                                      |
v                                      v
[F] -> [A] -> [B] -> [C] -> [D] -> [E] -> None

Sau khi bỏ E:
H                              T
|                              |
v                              v
[F] -> [A] -> [B] -> [C] -> [D] -> None
```

## 5. Bảng trường hợp biên

### 5.1. `add_first(name)`

| Trạng thái trước | Xử lý | Trạng thái sau |
|---|---|---|
| Rỗng (`head = tail = None`) | Tạo node, gán `node.next = head`, `head = node`; vì tail None nên `tail = node` | head và tail cùng trỏ node mới |
| Có một node | Node mới trỏ node cũ, cập nhật head | tail vẫn là node cũ |
| Có nhiều node | Node mới trỏ head cũ, cập nhật head | tail không đổi |

### 5.2. `remove(name)`

| Trường hợp | Xử lý | Kết quả |
|---|---|---|
| Danh sách rỗng | Không tìm thấy node | False, head/tail vẫn None |
| Chỉ có một node và trúng node đó | Cập nhật head; sau đó tail cũng về None | Danh sách rỗng |
| Trúng head | `head = current.next` | Tail không đổi, trừ khi danh sách chỉ có một node |
| Trúng tail | Node trước nối tới None; `tail = previous` | Tail lùi về node trước |
| Trúng node giữa | Node trước nối tới node sau | Head/tail không đổi |
| Không có tên cần xóa | Không thay đổi liên kết | False |

## 6. Độ phức tạp

Gọi `n` là số chương trình trong danh sách.

| Phương thức | Big-O | Giải thích |
|---|---:|---|
| `add_first` | O(1) | Chỉ cập nhật một số con trỏ |
| `find` | O(n) | Có thể phải duyệt toàn bộ danh sách |
| `remove` | O(n) | Cần tìm node và node đứng trước |
| `watch` | O(n) | Tìm chương trình; thao tác chuyển lên đầu là O(1). Nếu thêm mới và vượt giới hạn, tìm/xóa tail theo tên vẫn O(n) trong cách cài đặt này |
| `get_next` | O(1) | Đọc head |
| `count` | O(1) | Dùng biến size |
| `to_text` | O(n) | Duyệt tất cả node |

Vì danh sách bị giới hạn tối đa 5 phần tử trong nghiệp vụ, chi phí thực tế rất nhỏ. Tuy nhiên, phân tích Big-O vẫn tính theo n tổng quát.

"""Sáu nhóm kiểm tra cơ bản cho FPT Play Continue Watching CLI."""

import subprocess
import sys

from xem_tiep import ContinueList, make_list


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def test_make_list_and_display():
    items = make_list()
    check(items.to_text() == "Cà phê sáng -> V-League vòng 5 -> Thời sự 19h -> Phim tối thứ Bảy -> None", "Danh sách mẫu sai")
    check(items.count() == 4, "Số lượng mẫu sai")


def test_add_to_empty_and_remove_only_node():
    items = ContinueList()
    items.add_first("Một")
    check(items.head is items.tail, "Thêm vào rỗng phải cập nhật cả head và tail")
    check(items.remove("Một"), "Phải xóa được node duy nhất")
    check(items.head is None and items.tail is None and items.count() == 0, "Xóa node duy nhất phải làm rỗng danh sách")


def test_watch_existing_tail():
    items = ContinueList()
    for name in ["D", "C", "B", "A"]:
        items.add_first(name)
    items.watch("D")
    check(items.to_text() == "D -> A -> B -> C -> None", "Chuyển tail lên đầu sai")
    check(items.tail.data == "C", "Tail phải lùi về node trước")


def test_limit_and_no_duplicates():
    items = ContinueList()
    for name in ["A", "B", "C", "D", "E"]:
        items.watch(name)
    removed = items.watch("F")
    check(removed == "A", "Khi thêm phần tử thứ sáu phải bỏ phần tử cũ nhất")
    check(items.to_text() == "F -> E -> D -> C -> B -> None", "Giới hạn 5 phần tử sai")
    before = items.count()
    items.watch("F")
    check(items.count() == before, "Mở lại head không được tạo bản trùng")


def test_remove_cases():
    items = ContinueList()
    check(items.remove("không có") is False, "Xóa tên không tồn tại phải trả False")
    for name in ["A", "B", "C"]:
        items.watch(name)
    check(items.remove("B"), "Không xóa được node giữa")
    check(items.remove("C"), "Không xóa được tail")
    check(items.tail.data == "A", "Tail sau khi xóa sai")
    check(items.remove("A"), "Không xóa được head cuối cùng")
    check(items.head is None and items.tail is None, "Danh sách phải rỗng")


def test_cli_invalid_and_valid_inputs():
    user_input = "\n".join([
        "1",
        "2", "",                 # Tên trống
        "2", "X" * 41,           # Tên quá dài
        "9",                     # Menu sai
        "2", "Thời sự 19h",      # Mở lại chương trình có sẵn
        "4", "Không tồn tại",    # Xóa tên không có
        "3",
        "5",
        "",
    ])
    result = subprocess.run(
        [sys.executable, "main.py"],
        input=user_input,
        text=True,
        capture_output=True,
        check=True,
    )
    output = result.stdout
    expected = [
        "Có 4 chương trình",
        "Tên chương trình không được để trống và không quá 40 ký tự.",
        "Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.",
        "Đang xem: Thời sự 19h.",
        "Không tìm thấy chương trình trong danh sách Xem tiếp.",
        "Đã thoát FPT Play - Xem tiếp.",
    ]
    for phrase in expected:
        check(phrase in output, f"Thiếu thông báo: {phrase}")


if __name__ == "__main__":
    tests = [
        test_make_list_and_display,
        test_add_to_empty_and_remove_only_node,
        test_watch_existing_tail,
        test_limit_and_no_duplicates,
        test_remove_cases,
        test_cli_invalid_and_valid_inputs,
    ]
    for index, test in enumerate(tests, start=1):
        test()
        print(f"Mục {index}/6: ĐẠT")
    print("Tất cả 6 mục kiểm tra đều đạt.")

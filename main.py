"""Giao diện dòng lệnh FPT Play - Xem tiếp."""

from xem_tiep import make_list


MENU = """===== FPT PLAY - XEM TIẾP =====
1. Xem danh sách
2. Mở một chương trình
3. Xem tiếp
4. Đánh dấu đã xem xong
5. Thoát"""


def valid_name(name):
    """Tên hợp lệ phải có từ 1 đến 40 ký tự sau khi bỏ khoảng trắng thừa."""
    name = name.strip()
    return name if 1 <= len(name) <= 40 else None


def run():
    continue_list = make_list()
    print(MENU)

    while True:
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(continue_list.to_text())
            print(f"Có {continue_list.count()} chương trình")

        elif choice == "2":
            raw_name = input("Tên chương trình: ")
            name = valid_name(raw_name)
            if name is None:
                print("Tên chương trình không được để trống và không quá 40 ký tự.")
            else:
                oldest_name = continue_list.watch(name)
                print(f"Đang xem: {name}.")
                if oldest_name is not None:
                    print(f"Đã bỏ chương trình cũ nhất: {oldest_name}.")

        elif choice == "3":
            name = continue_list.get_next()
            if name is None:
                print("Danh sách Xem tiếp đang trống.")
            else:
                print(f"Đang xem: {name}.")

        elif choice == "4":
            raw_name = input("Tên chương trình: ")
            name = valid_name(raw_name)
            if name is None:
                print("Tên chương trình không được để trống và không quá 40 ký tự.")
            elif continue_list.mark_finished(name):
                print(f"Đã xóa chương trình: {name}.")
            else:
                print("Không tìm thấy chương trình trong danh sách Xem tiếp.")

        elif choice == "5":
            print("Đã thoát FPT Play - Xem tiếp.")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")

        print("\n[menu chính]")


if __name__ == "__main__":
    run()

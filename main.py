
"""Chương trình menu dòng lệnh lịch sử xem Galaxy Play. Chạy: python main.py"""

from lich_su_xem import make_history, watch, undo_last, import_old


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY PLAY - LỊCH SỬ XEM =====")
    print("1. Xem lịch sử")
    print("2. Xem một phim")
    print("3. Xóa mục vừa xem")
    print("4. Nhập mục cũ từ thiết bị khác")
    print("5. Thoát")


def main():
    """Vòng lặp menu chính."""
    history = make_history()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print("1. Mới nhất trước  2. Cũ nhất trước")
            order = input("Chọn thứ tự: ").strip()

            if order == "1":
                print(history.to_text_backward())
                print(f"{history.size} mục")
            elif order == "2":
                print(history.to_text())
                print(f"{history.size} mục")
            else:
                print("Lỗi: Vui lòng chọn 1 hoặc 2")

        elif choice == "2":
            text = input("Tên phim: ")

            try:
                title, removed = watch(history, text)
                print(f"Đã ghi {title} vào lịch sử.")

                if removed is not None:
                    print(f"Đã bỏ mục cũ nhất: {removed}")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                title = undo_last(history)
                print(f"Đã xóa mục vừa xem: {title}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            text = input("Tên phim cũ: ")

            try:
                title = import_old(history, text)
                print(f"Đã nhập {title} vào đầu lịch sử.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")


if __name__ == "__main__":
    main()

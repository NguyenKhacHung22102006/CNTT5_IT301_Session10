"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(f"Đang đọc: {reader.current}")

        elif choice == "2":
            code = input("Mã bài: ").strip()
            try:
                current = visit(reader, code)
                print(f"Đang đọc: {current}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                current = go_back(reader)
                print(f"Đang đọc: {current}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            try:
                current = go_forward(reader)
                print(f"Đang đọc: {current}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("1. Xem bài có thể quay lại")
            print("2. Xem bài có thể tiến tới")
            print("3. Quay lại menu chính")
            subchoice = input("Chọn chức năng lịch sử (1-3): ").strip()
            if subchoice == "1":
                back_history = history(reader, "back")
                print(", ".join(back_history) if back_history else "(trống)")
            elif subchoice == "2":
                forward_history = history(reader, "forward")
                print(", ".join(forward_history) if forward_history else "(trống)")
            elif subchoice == "3":
                pass
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "6":
            print("Cảm ơn bạn đã đọc VnExpress!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()

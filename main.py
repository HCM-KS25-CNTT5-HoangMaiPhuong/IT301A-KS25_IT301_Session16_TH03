"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                show_schedule(shows)
            elif choice == "2":
                code = input("Mã suất: ")
                film = input("Tên phim: ")
                time = input("Giờ chiếu (HH:MM): ")
                seats = input("Số ghế trống: ")
                print(f"Đã thêm suất {add_show(shows, code, film, time, seats)}")
            elif choice == "3":
                code = input("Mã suất: ")
                qty = input("Số vé: ")
                remaining = book(shows, code, qty)
                print(f"Đặt vé thành công. Còn {remaining} ghế")
            elif choice == "4":
                print("Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


def show_schedule(shows):
    print("1. Theo giờ chiếu")
    print("2. Theo ghế trống")
    choice = input("Xếp theo (1-2): ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
        return
    rows, passes = sort_shows(shows, "gio" if choice == "1" else "ghe")
    for code, film, time, seats in rows:
        status = f"{seats} ghế trống" if seats else "Hết vé"
        print(f"{code} | {time} | {film} | {status}")
    print(f"(xếp xong sau {passes} lượt)")


if __name__ == "__main__":
    main()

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
        choice = input("Chọn chức năng (1-4): ").strip()
        try:
            if choice == "1":
                print("1. Theo giờ chiếu")
                print("2. Theo ghế trống")
                sub = input("Chọn cách xếp: ").strip()
                if sub in ("1", "2"):
                    mode = "gio" if sub == "1" else "ghe"
                    rows, passes = sort_shows(shows, mode)
                    for code, film, time_str, seats in rows:
                        status = "Hết vé" if seats == 0 else f"{seats} ghế trống"
                        print(f"{code} | {time_str} | {film} | {status}")
                    print(f"(xếp xong sau {passes} lượt)")
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
            elif choice == "2":
                code = input("Nhập mã suất: ")
                film = input("Nhập tên phim: ")
                time_text = input("Nhập giờ chiếu (HH:MM): ")
                seats_text = input("Nhập số ghế trống: ")
                new_code = add_show(shows, code, film, time_text, seats_text)
                print(f"Đã thêm suất {new_code}.")
            elif choice == "3":
                code = input("Nhập mã suất cần đặt: ")
                qty_text = input("Nhập số vé (1-10): ")
                rem = book(shows, code, qty_text)
                print(f"Đặt vé thành công. Còn {rem} ghế.")
            elif choice == "4":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()

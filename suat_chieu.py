"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    if not isinstance(text, str):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    t = text.strip()
    if len(t) != 5 or t[2] != ":" or not (t[:2].isascii() and t[:2].isdigit() and t[3:].isascii() and t[3:].isdigit()):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour = int(t[:2])
    minute = int(t[3:])
    if hour < 8 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return t


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    target = code.strip().upper() if isinstance(code, str) else ""
    for show in shows:
        if show[0].upper() == target:
            return show
    raise ValueError(f"Không có suất {target}")


def _parse_int_in_range(text, low, high, err_msg):
    if isinstance(text, bool):
        raise ValueError(err_msg)
    if isinstance(text, int):
        value = text
    elif isinstance(text, str):
        try:
            value = int(text.strip())
        except ValueError as err:
            raise ValueError(err_msg) from err
    else:
        raise ValueError(err_msg)
    if value < low or value > high:
        raise ValueError(err_msg)
    return value


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code_norm = code.strip().upper() if isinstance(code, str) else ""
    if not code_norm or any(s[0].upper() == code_norm for s in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code_norm}")
    film_norm = film.strip() if isinstance(film, str) else ""
    if not film_norm:
        raise ValueError("Tên phim không được để trống")
    t = check_time(time_text)
    seats = _parse_int_in_range(seats_text, 0, 200, "Số ghế phải là số nguyên từ 0 đến 200")
    shows.append([code_norm, film_norm, t, seats])
    return code_norm


def _show_key(show, mode):
    if mode == "gio":
        return (show[2], show[0])
    if mode == "ghe":
        return (-show[3], show[0])
    raise ValueError("Chế độ xếp không hợp lệ")


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    rows = [r[:] for r in shows]
    n = len(rows)
    passes = 0
    for i in range(n - 1):
        passes += 1
        swapped = False
        for j in range(n - 1 - i):
            if _show_key(rows[j], mode) > _show_key(rows[j + 1], mode):
                rows[j], rows[j + 1] = rows[j + 1], rows[j]
                swapped = True
        if not swapped:
            break
    return rows, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    qty = _parse_int_in_range(qty_text, 1, 10, "Số vé phải từ 1 đến 10")
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]

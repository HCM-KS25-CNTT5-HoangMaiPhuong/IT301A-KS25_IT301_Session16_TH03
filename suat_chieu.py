"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""
import re


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    time = text.strip()
    if not re.fullmatch(r"(?:0[89]|1[0-9]|2[0-3]):[0-5][0-9]", time):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return time


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = code.strip().upper()
    for show in shows:
        if show[0].upper() == code:
            return show
    raise ValueError(f"Không có suất {code}")


def _read_integer(text, minimum, maximum, message):
    text = text.strip()
    if not re.fullmatch(r"[+-]?[0-9]+", text):
        raise ValueError(message)
    try:
        number = int(text)
    except ValueError:
        raise ValueError(message) from None
    if not minimum <= number <= maximum:
        raise ValueError(message)
    return number


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code = code.strip().upper()
    if not code or any(show[0].upper() == code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code}")
    film = film.strip()
    if not film:
        raise ValueError("Tên phim không được để trống")
    time = check_time(time_text)
    seats = _read_integer(seats_text, 0, 200, "Số ghế phải là số nguyên từ 0 đến 200")
    shows.append([code, film, time, seats])
    return code


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if mode not in ("gio", "ghe"):
        raise ValueError("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")

    def key(show):
        primary = show[2] if mode == "gio" else -show[3]
        return primary, show[0].upper()

    rows = [show[:] for show in shows]
    passes = 0
    for end in range(len(rows) - 1, 0, -1):
        changed = False
        passes += 1
        for index in range(end):
            if key(rows[index]) > key(rows[index + 1]):
                rows[index], rows[index + 1] = rows[index + 1], rows[index]
                changed = True
        # Sau mỗi lượt, hàng cuối của đoạn đã nằm đúng chỗ.
        if not changed:
            break
    return rows, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    qty = _read_integer(qty_text, 1, 10, "Số vé phải từ 1 đến 10")
    show = find_show(shows, code)
    if qty > show[3]:
        raise ValueError(f"Suất {show[0].upper()} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]

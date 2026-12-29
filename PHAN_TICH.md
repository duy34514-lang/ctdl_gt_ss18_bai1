# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| `1.1. Xem theo giờ chiếu` | Chọn `1` trong menu phụ (`str`) | In từng dòng `<mã> \| <HH:MM> \| <phim> \| <trạng thái>` (0 ghế in `Hết vé`) theo giờ tăng dần, cuối cùng `(xếp xong sau <p> lượt)` | Danh sách rỗng → `(xếp xong sau 0 lượt)` |
| `1.2. Xem theo ghế trống` | Chọn `2` trong menu phụ (`str`) | In như trên nhưng ghế trống giảm dần, cuối cùng `(xếp xong sau <p> lượt)` | Chọn sai menu phụ (khác `1-2`) → `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| `2. Thêm suất chiếu` | `code`, `film`, `time_text`, `seats_text` (`str`) | Thêm suất vào `shows` gốc; in `Đã thêm suất <MÃ>.` | Mã trống/trùng (không phân biệt hoa thường) → `Lỗi: Mã suất trống hoặc đã có: <MÃ>`; tên phim rỗng → `Lỗi: Tên phim không được để trống`; giờ sai dạng/ngoài `08:00..23:59` → `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`; số ghế ngoài `0..200` hoặc không nguyên → `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| `3. Đặt vé` | `code`, `qty_text` (`str`) | Trừ `qty` ghế của suất tương ứng; in `Đặt vé thành công. Còn <rem> ghế.` | Không thấy mã suất → `Lỗi: Không có suất <MÃ>`; số vé ngoài `1..10` hoặc không nguyên → `Lỗi: Số vé phải từ 1 đến 10`; không đủ ghế → `Lỗi: Suất <MÃ> chỉ còn <còn> ghế` |
| `4. Thoát` / chọn sai | `choice` (`str`) | Nhập `4` → `Tạm biệt!` rồi thoát | Nhập ngoài `1-4` → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo `shows = make_shows()` gồm 5 suất mẫu (`S1`–`S5`).
2. Vòng lặp `while True`: gọi `show_menu()` và đọc `choice`.
3. Trong khối `try ... except ValueError as err`:
   - Nhánh `1`: hiển thị menu phụ (`1. Theo giờ chiếu`, `2. Theo ghế trống`), đọc `sub`. Nếu `sub` là `"1"` hoặc `"2"`, gọi `sort_shows(shows, mode)` tạo **bản chép mới** rồi in danh sách và số lượt; nếu sai thì báo `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`.
   - Nhánh `2`: đọc đủ 4 thông tin (`code`, `film`, `time_text`, `seats_text`) rồi gọi `add_show`.
   - Nhánh `3`: đọc `code` và `qty_text`, gọi `book`.
   - Nhánh `4`: in `Tạm biệt!` và `break`.
4. Mọi ngoại lệ `ValueError` được bắt ở `main()` và in chuẩn `Lỗi: <thông báo>`.

## 3. Hàm so sánh cho hai cách xếp

Không dùng `sort()`/`sorted()`, hàm `_show_key(show, mode)` trả về khóa tuple để so sánh trực tiếp trong Bubble sort:
- Chế độ **`"gio"`** (giờ tăng dần, cùng giờ theo mã tăng dần):
  `(show[2], show[0])` — vì giờ chuẩn dạng `HH:MM` có 2 chữ số cố định nên so sánh chuỗi tương đương so sánh thời gian thực.
- Chế độ **`"ghe"`** (ghế trống giảm dần, cùng số ghế theo mã tăng dần):
  `(-show[3], show[0])` — dùng `-show[3]` để ghế nhiều hơn có khóa nhỏ hơn và nổi lên đầu.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

**Giải thuật:**
1. Sao chép `rows = [r[:] for r in shows]` (không sửa lịch gốc).
2. Đặt `n = len(rows)`, `passes = 0`.
3. Lặp `i` từ `0` đến `n - 2`:
   - Tăng `passes += 1`, đặt `swapped = False`.
   - Lặp `j` từ `0` đến `n - 2 - i`: nếu `_show_key(rows[j], mode) > _show_key(rows[j + 1], mode)` thì đổi chỗ và gán `swapped = True`.
   - Nếu `not swapped` thì `break` (dừng sớm vì dãy đã có thứ tự).
4. Trả về `(rows, passes)`.

**Lưu đồ:**
```text
[Bắt đầu sort_shows(shows, mode)]
              │
              ▼
  rows = bản chép shows; passes = 0; i = 0
              │
              ▼
         i < n - 1 ? ───(Không)──► Trả (rows, passes)
              │ (Có)
              ▼
  passes += 1; swapped = False
  Duyệt j = 0 .. n - 2 - i:
     nếu key(rows[j]) > key(rows[j+1]):
         đổi chỗ rows[j], rows[j+1]; swapped = True
              │
              ▼
        swapped == False ? ──(Có)──► Trả (rows, passes)
              │ (Không)
              ▼
           i += 1 ──► quay lại vòng i
```

**Chạy tay trên `make_shows()` với `mode = "gio"`** (ban đầu: `[S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)]`):

| Lượt | Các lần hoán đổi | Trạng thái sau lượt | `swapped` |
| --- | --- | --- | --- |
| 1 (`j = 0..3`) | `(S1, S2)`, `(S1, S3)`, `(S1, S4)` | `[S2(09:15), S3(14:00), S4(10:45), S1(19:30), S5(21:50)]` | `True` |
| 2 (`j = 0..2`) | `(S3, S4)` | `[S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)]` | `True` |
| 3 (`j = 0..1`) | Không đổi chỗ nào | `[S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)]` | `False` → **Dừng sớm** |

Kết quả: `["S2", "S4", "S3", "S1", "S5"]` sau đúng **3 lượt** (tiết kiệm 1 lượt so với bản không cờ). Độ phức tạp thời gian: xấu nhất/trung bình $O(n^2)$, tốt nhất $O(n)$ (1 lượt khi đã có thứ tự); bộ nhớ phụ: $O(n)$ do trả về bản chép mới.

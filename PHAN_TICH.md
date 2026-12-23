# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem theo giờ | Menu chính `1`, menu phụ `1` | Giờ tăng dần. Cùng giờ thì mã nhỏ hơn đứng trước. In số lượt. | Suất 0 ghế hiện `Hết vé`. Lịch đã xếp với ít nhất 2 suất chạy 1 lượt. |
| Xem theo ghế | Menu chính `1`, menu phụ `2` | Số ghế giảm dần. Cùng số ghế thì mã nhỏ hơn đứng trước. In số lượt. | `S1` đứng trước `S5` khi cùng 42 ghế. Hai lựa chọn xem đều giữ thứ tự nhập của lịch gốc. |
| Thêm suất | Menu `2`, mã, tên phim, giờ, số ghế dưới dạng chuỗi | Thêm một hàng vào cuối lịch, in `Đã thêm suất <mã>`. | Mã trống hoặc trùng sau khi viết hoa, tên trống, giờ sai định dạng hoặc phạm vi, ghế ngoài 0–200 hay có phần thập phân đều lỗi. Lịch giữ nguyên. |
| Đặt vé | Menu `3`, mã suất và chuỗi số vé | Giảm số ghế của suất, in `Đặt vé thành công. Còn <k> ghế`. | Mã không tồn tại, số vé ngoài 1–10 hoặc vượt số ghế trống đều lỗi. Số ghế giữ nguyên. |
| Thoát | Menu `4` | In `Tạm biệt!`. | EOF cũng kết thúc vòng lặp. |

Ví dụ giờ sai gồm `07:59`, `24:00`, `9:15`, `09:60`, `09-15` và chữ.
Giờ `08:00` và `23:59` đều hợp lệ. Mã ` s3 ` được chuẩn hóa thành `S3`.
Đặt đủ 5 vé cho suất còn 5 ghế làm suất hết vé. Lần đặt tiếp báo `Lỗi: Suất S3 chỉ còn 0 ghế`.

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo lịch bằng `make_shows()`, hiện menu chính rồi đọc lựa chọn.
2. Khi xem, menu phụ chọn khóa theo giờ hoặc ghế. Lựa chọn sai in `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` rồi về menu chính. Lựa chọn đúng cho xếp bản chép và in các hàng cùng số lượt.
3. Khi thêm, chuẩn hóa mã bằng cách bỏ khoảng trắng hai đầu và viết hoa. Kiểm tra mã, tên, giờ, số ghế trước khi thêm hàng.
4. Khi đặt vé, kiểm tra số vé, tìm suất theo mã đã chuẩn hóa và kiểm tra số ghế. Chỉ cập nhật ghế khi tất cả kiểm tra đều đạt.
5. Menu bắt `ValueError`, in `Lỗi: <thông báo>` và nhận lệnh tiếp. Lựa chọn ngoài 1–4 báo lỗi menu chính. Lựa chọn 4 in lời chào và kết thúc.

## 3. Hàm so sánh cho hai cách xếp

- Theo giờ, khóa là `(gio, ma_viet_hoa)`. Giờ đã có đúng hai chữ số cho giờ và phút nên thứ tự chuỗi trùng thứ tự thời gian.
- Theo ghế, khóa là `(-so_ghe_trong, ma_viet_hoa)`. Nhiều ghế hơn cho giá trị âm nhỏ hơn.
- Suất `a` đứng trước `b` nếu khóa của `a` nhỏ hơn khóa của `b`. Bubble sort đổi chỗ hai suất kề nhau khi khóa bên trái lớn hơn. Hai khóa hoàn toàn bằng nhau giữ thứ tự tương đối.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

Sao chép các hàng của lịch và đặt số lượt bằng 0. Trong mỗi lượt, xóa cờ đổi chỗ, tăng bộ đếm rồi duyệt từng cặp kề từ trái sang phải trong đoạn chưa chốt. Nếu cặp sai thứ tự, đổi chỗ và bật cờ. Sau mỗi lượt, hàng cuối đoạn nằm đúng vị trí. Dừng khi một lượt không đổi chỗ hoặc đoạn còn ít hơn hai hàng.

```mermaid
flowchart TD
    A["Chép lịch, đặt số lượt bằng 0"] --> B{"Đoạn còn ít nhất hai hàng?"}
    B -- Có --> C["Tăng số lượt, tắt cờ"]
    C --> D["So cặp kề tiếp theo"]
    D --> E{"Khóa trái lớn hơn khóa phải?"}
    E -- Có --> F["Đổi chỗ, bật cờ"]
    E -- Không --> G{"Còn cặp trong đoạn?"}
    F --> G
    G -- Có --> D
    G -- Không --> H{"Cờ đổi chỗ đã bật?"}
    H -- Có --> I["Bỏ vị trí cuối khỏi đoạn"]
    I --> B
    H -- Không --> J["Trả lịch đã xếp và số lượt"]
    B -- Không --> J
```

| Lượt | Cặp đổi chỗ theo giờ | Lịch cuối lượt | Cờ |
|---|---|---|---|
| Ban đầu | | S1, S2, S3, S4, S5 | |
| 1 | S1/S2, S1/S3, S1/S4 | S2, S3, S4, S1, S5 | Bật |
| 2 | S3/S4 | S2, S4, S3, S1, S5 | Bật |
| 3 | Không có | S2, S4, S3, S1, S5 | Tắt |

Lượt 2 có đổi chỗ nên cờ chưa đủ để kết luận cả đoạn còn lại đã đúng thứ tự. Lượt 3 xác nhận không còn cặp sai và dừng sớm.

Với `n` suất, trường hợp đã xếp chạy đúng `n - 1` phép so sánh khi `n ≥ 2`, tức O(n). Trường hợp đảo ngược cần `n(n - 1)/2` phép, tức O(n²). Bản chép cần O(n) ô lưu hàng. Lịch rỗng và lịch một suất có 0 lượt vì không có cặp để so.

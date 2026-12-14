# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| 1. Xem quầy thuốc | Không nhập gì | Mỗi thuốc một dòng dạng `<i>. <mã> \| <tên> \| <số hộp> hộp`, sau đó in `Đang lưu <size>/<capacity> ô, đã chép <copies> lần` | Ô trống dự phòng không in ra (`items()` chỉ lấy `size` phần tử đầu) |
| 2. Nhập thuốc | `code` (`str`), `name` (`str`), `qty_text` (`str`) | `Đã cộng thêm <mã>: còn <n> hộp.` hoặc `Đã thêm mới <mã>: còn <n> hộp.` | `Lỗi: Mã thuốc phải có dạng LC và 3 chữ số`, `Lỗi: Số hộp phải là số nguyên dương`, `Lỗi: Tên thuốc không được để trống` |
| 3. Tra cứu thuốc | `code` (`str`) | `Vị trí <i>: <tên>, còn <n> hộp (so sánh <k> mã).` hoặc `Không có thuốc này (so sánh <k> mã).` | Mã sai dạng không làm sập chương trình, vẫn trả kết quả tìm kiếm/không tìm thấy an toàn |
| 4. Bán thuốc | `code` (`str`), `qty_text` (`str`) | Thông báo bán thành công và số hộp còn lại | `Lỗi: Không có thuốc <MÃ>`, `Lỗi: Số hộp phải là số nguyên dương`, `Lỗi: Không đủ hàng: còn <n> hộp` |
| Menu chính / Thoát | `choice` (`str`) | Chức năng `5` thoát vòng lặp và in `Đã đóng quầy. Chúc sức khỏe!` | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo quầy mẫu bằng `make_shelf()` với 3 thuốc `LC101`, `LC102`, `LC103`, đặt `copies = 0` và `checks = 0`.
2. Vào vòng lặp chính: gọi `show_menu()` và nhận `choice` từ người dùng.
3. Nếu chọn `1`: gọi `show_shelf(shelf)` để in danh sách thuốc đang có và trạng thái `<size>/<capacity>`, `<copies>`.
4. Nếu chọn `2` hoặc `4`: đọc dữ liệu nhập, gọi `receive(...)` hoặc `sell(...)` trong khối `try...except ValueError`; nếu hợp lệ thì in thông báo kết quả, nếu lỗi thì in `Lỗi: <thông báo>` và giữ nguyên dữ liệu trên quầy.
5. Nếu chọn `3`: đọc mã thuốc, gọi `shelf.find(code)`, lấy `shelf.checks` và in vị trí/thông tin thuốc hoặc thông báo không có.
6. Nếu chọn `5`: in lời chào kết thúc và thoát vòng lặp; nếu nhập khác `1..5`: in thông báo lỗi menu và quay lại đầu vòng lặp.

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | `size` | `capacity` | `copies` |
| :--- | :--- | :--- | :--- |
| 1 | 1 | 2 | 1 |
| 2 | 2 | 4 | 3 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

Tổng số lần chép khi thêm n thuốc: Khi vùng lưu trữ đầy (`size == capacity`), mảng cấp phát vùng mới gấp đôi (`2 * capacity`) và chép toàn bộ `size` phần tử sang. Các lần chép xảy ra tại các mốc lũy thừa của 2 (`1, 2, 4, 8, ...`), nên với `n` lần thêm, tổng số lần chép tối đa nhỏ hơn `2n` (xấp xỉ `O(n)` cho cả chuỗi `n` lần thêm). Thêm vào cuối vẫn nhanh tính trung bình vì đa số lần `append` chỉ gán trực tiếp vào ô trống (`O(1)`), còn chi phí chép lớn chỉ xuất hiện rải rác nên chia đều được `O(1)` khấu hao.

## 4. Tìm theo mã và Big-O

- Số lần so sánh (`checks`) của `find` trên danh sách có `n` thuốc:
  - Mã ở đầu (chỉ số `0`): `1` lần.
  - Mã ở cuối (chỉ số `n - 1`): `n` lần.
  - Mã không có: `n` lần.

| Thao tác | Big-O | Lý do |
| :--- | :--- | :--- |
| `append` (không đổi vùng) | `O(1)` | Gán thẳng phần tử vào chỉ số `_size` và tăng `_size` lên 1 |
| `append` (có đổi vùng) | `O(1)` khấu hao (`O(n)` lượt đổi vùng) | Lần đổi vùng phải chép `_size` phần tử sang vùng mới, nhưng chia đều trên chuỗi thao tác vẫn là `O(1)` khấu hao |
| `find` | `O(n)` (`O(1)` tốt nhất khi ở đầu) | Duyệt tuần tự qua tối đa `_size` phần tử để so khớp mã |
| `items` | `O(n)` | Duyệt qua `_size` phần tử thật để tạo danh sách kết quả |
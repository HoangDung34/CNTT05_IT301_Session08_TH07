# Phân tích và thiết kế: hành trình Vietnam Airlines

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | `choice` (`str`: `"1"`–`"5"`) | Thực thi chức năng tương ứng | Nhập ngoài `1`–`5` hoặc ký tự lạ: Báo lựa chọn không hợp lệ, in lại menu chính |
| 1. Xem hành trình | Không có | Chuỗi lộ trình dạng `HAN -> DAD -> SGN -> PQC -> None` | Danh sách rỗng (`head = None`): In `None` (hoặc hành trình rỗng) |
| 2. Thêm sân bay | `code` (`str`: 3 chữ cái, chấp nhận chữ thường) | Chuẩn hóa in hoa, nối vào `tail` và in `Đã thêm <MÃ>.` | - Không đủ/quá 3 chữ cái hoặc chứa số/ký tự đặc biệt: Báo mã sân bay không hợp lệ<br>- Trùng với sân bay ở `tail` hiện tại: Báo trùng điểm cuối, không thêm |
| 3. Đảo chiều* | `sub_choice` (`str`: `"1"` hoặc `"2"`) | Đảo tại chỗ (in-place), cập nhật `head`, `tail` và in `Chiều về: <lộ trình>` | - Chọn ngoài `1`, `2`: Báo chọn giải pháp sai, không làm thay đổi hành trình<br>- Rỗng / 1 điểm: Giữ nguyên, không lỗi `NoneType` |
| 4. Đo so sánh | Không có | Bảng thời gian chạy (ms) của `reverse_v1` và `reverse_v2` với n thuộc {1000,2000,4000} | Dữ liệu lớn tự sinh độc lập cho mỗi lần đo để đảm bảo công bằng, không làm hỏng hành trình hiện tại |
| 5. Thoát | Không có | Kết thúc vòng lặp và thoát chương trình | Không có |

## 2. Luồng chương trình

1. Khởi tạo hành trình mẫu bằng `make_route()` (`HAN -> DAD -> SGN -> PQC`).
2. Bắt đầu vòng lặp vô hạn `while True`:
   - In menu chính (chức năng 1 đến 5) và đọc chuỗi `choice = input().strip()`.
   - Nếu `choice == "1"`: Gọi `route.to_text()` và in kết quả.
   - Nếu `choice == "2"`: Nhập `code`, kiểm tra độ dài 3 chữ cái (`isalpha()`) và khác `route.tail.data`. Nếu hợp lệ thì gọi `route.add_last(code.upper())` và in `Đã thêm <MÃ>.`; ngược lại in thông báo lỗi.
   - Nếu `choice == "3"`: In menu phụ (`1. Giải pháp 1  2. Giải pháp 2`), đọc `sub`. Gọi `reverse_v1(route)` (nếu `"1"`) hoặc `reverse_v2(route)` (nếu `"2"`), sau đó in `Chiều về: ` kèm `route.to_text()`. Nếu nhập sai thì báo lỗi.
   - Nếu `choice == "4"`: Lần lượt tạo các danh sách liên kết kích thước `1000`, `2000`, `4000`; dùng `time.perf_counter()` đo thời gian chạy của từng giải pháp và in bảng đối chiếu.
   - Nếu `choice == "5"`: Thoát vòng lặp (`break`).
   - Trường hợp khác: In thông báo nhập sai và lặp lại bước 2.

## 3. Hai giải pháp

### Giải pháp 1: Lặp tìm node kế cuối để đảo chiều từng bước (O(n^2))
Ý tưởng: Giữ lại `tail` ban đầu làm `head` mới. Mỗi bước, duyệt từ `head` cũ để tìm node đứng ngay trước `curr` (node đang xét từ cuối lên), trỏ `curr.next` về node trước đó. Lặp lại cho đến khi về tới `head` cũ thì gán `head.next = None` và cập nhật lại `head`, `tail`.

### Giải pháp 2: Ba con trỏ trượt đảo chiều tại chỗ trong một lượt duyệt ($O(n)$)
Ý tưởng: Dùng 3 con trỏ `prev`, `curr`, `next_node` đi một mạch từ `head` đến `tail`. Tại mỗi bước, lưu tạm node kế tiếp, bẻ ngược liên kết `curr.next` trỏ về `prev`, rồi tịnh tiến cả 3 con trỏ lên phía trước. Cuối cùng cập nhật lại `head` và `tail`.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n^2) — Thời gian tăng gấp ~4 lần khi $n$ tăng gấp đôi (tham khảo đề: ~160.42 ms tại n=4.000) | O(n) — Thời gian tăng tuyến tính, xử lý 200.000 điểm dưới 1 giây (tham khảo đề: ~0.17 ms tại n=4.000) |
| Bộ nhớ phụ | O(1) — Chỉ dùng thêm vài biến con trỏ, không tạo node/list mới | O(1) — Chỉ dùng đúng 3 biến con trỏ (`prev`, `curr`, `next_node`), không tạo node/list mới |
| Độ dễ đọc | Trung bình — Phải dùng 2 vòng lặp lồng nhau để dò ngược con trỏ | Cao — Logic tuyến tính, duyệt một chiều từ đầu đến cuối danh sách |
| Dễ bảo trì | Thấp — Dễ sai điều kiện dừng hoặc quên ngắt `old_head.next = None` gây lặp vô hạn | Cao — Thuật toán chuẩn cho danh sách liên kết, dễ kiểm soát `head` và `tail` |
| Phù hợp hệ thống đặt vé | Kém — Gây nghẽn cổ chai khi kiểm thử tải với hành trình giả lập dài | Rất cao — Tốc độ tức thì, bảo toàn địa chỉ node cho hệ thống giá vé |

Phiên bản Python, máy đo: python 3.14, laptop

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 9.65 | 0.04 |
| 2.000 | 40.92 | 0.08 |
| 4.000 | 160.42 | 0.17 |

Lựa chọn và lý do: Chọn Giải pháp 2. Giải pháp này đạt độ phức tạp tối ưu O(n) về thời gian và O(1) về bộ nhớ phụ, đáp ứng yêu cầu đảo 200.000 điểm dưới 1 giây, giữ nguyên tham chiếu các đối tượng `Node` cho hệ thống giá vé và cập nhật chính xác cả hai đầu `head`, `tail` để thao tác thêm sân bay sau khi đảo không bị lỗi.

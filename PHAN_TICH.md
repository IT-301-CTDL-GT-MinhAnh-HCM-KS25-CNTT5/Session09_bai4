
# Phân tích và thiết kế: lịch sử xem Galaxy Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lịch sử | Lựa chọn thứ tự (str): 1 hoặc 2 | In danh sách mới nhất trước hoặc cũ nhất trước và số mục | Lỗi: Vui lòng chọn 1 hoặc 2 |
| Xem một phim | Tên phim (str) | Thêm phim vào cuối, trả về tên phim và tên mục bị xóa (nếu có) | Lỗi: Tên phim phải có từ 1 đến 40 ký tự |
| Xóa mục vừa xem | WatchHistory | Xóa node cuối, trả về tên phim | Lỗi: Lịch sử xem đang trống |
| Nhập mục cũ | Tên phim (str) | Thêm phim vào đầu, trả về tên phim | Lỗi: Tên phim phải có từ 1 đến 40 ký tự; Lịch sử đã đủ 6 mục, không nhập thêm mục cũ |
| Thoát | Lựa chọn 5 (str) | Kết thúc chương trình | Không có |

### Các trường hợp kiểm tra

- Tên phim rỗng hoặc chỉ chứa khoảng trắng: báo lỗi tên phim.
- Tên phim dài hơn 40 ký tự: báo lỗi tên phim.
- Tên phim hợp lệ: xóa khoảng trắng ở hai đầu trước khi lưu.
- Lịch sử có 6 mục, xem phim mới: thêm phim mới và xóa mục cũ nhất.
- Lịch sử có 6 mục, nhập mục cũ: từ chối nhập.
- Lịch sử rỗng, xóa mục vừa xem: báo lỗi lịch sử trống.
- Lựa chọn menu chính hoặc menu phụ không hợp lệ: thông báo lỗi và tiếp tục vòng lặp.
- Xóa node duy nhất: head và tail cùng trở về None, size trở về 0.

## 2. Luồng chương trình

### 2.1. Khởi tạo

1. Tạo đối tượng WatchHistory.
2. Thêm 4 phim mẫu bằng add_last.
3. Khởi động vòng lặp menu chính.

### 2.2. Xem lịch sử

1. Người dùng chọn chức năng 1.
2. Hiển thị menu phụ.
3. Nếu chọn 1: duyệt từ tail theo prev.
4. Nếu chọn 2: duyệt từ head theo next.
5. In số lượng mục bằng size.

### 2.3. Xem một phim

1. Nhập tên phim.
2. Kiểm tra tên bằng check_title.
3. Thêm phim vào cuối bằng add_last.
4. Nếu size lớn hơn 6, gọi remove_first để xóa mục cũ nhất.
5. In thông báo kết quả.

### 2.4. Xóa mục vừa xem

1. Kiểm tra lịch sử có rỗng không.
2. Nếu rỗng, báo lỗi.
3. Nếu có dữ liệu, gọi remove_last.
4. In tên phim vừa xóa.

### 2.5. Nhập mục cũ

1. Nhập tên phim.
2. Kiểm tra tên phim.
3. Nếu lịch sử đã đủ 6 mục, báo lỗi.
4. Nếu chưa đủ, gọi add_first.
5. In thông báo kết quả.

### 2.6. Thoát

1. Người dùng chọn 5.
2. In thông báo thoát.
3. Dừng vòng lặp bằng break.

## 3. Sơ đồ prev, next

Quy ước:
- head: node cũ nhất.
- tail: node mới nhất.
- prev: liên kết đến node phía trước.
- next: liên kết đến node phía sau.
- None: không có node tiếp theo hoặc trước đó.

### 3.1. remove_first khi có 3 node

Trước khi xóa:

None <- [A] <-> [B] <-> [C] -> None
         head              tail

Thực hiện:
- Lưu giá trị A.
- Chuyển head sang B.
- Đặt B.prev = None.
- Giảm size đi 1.

Sau khi xóa:

None <- [B] <-> [C] -> None
         head     tail

### 3.2. remove_last khi có 3 node

Trước khi xóa:

None <- [A] <-> [B] <-> [C] -> None
         head              tail

Thực hiện:
- Lưu giá trị C.
- Chuyển tail sang B.
- Đặt B.next = None.
- Giảm size đi 1.

Sau khi xóa:

None <- [A] <-> [B] -> None
         head     tail

### 3.3. remove_first khi có 1 node

Trước khi xóa:

None <- [A] -> None
         head
         tail

Thực hiện:
- Lưu giá trị A.
- Chuyển head sang head.next.
- Vì head mới bằng None nên đặt tail = None.
- Giảm size đi 1.

Sau khi xóa:

head = None
tail = None
size = 0

### 3.4. remove_last khi có 1 node

Trước khi xóa:

None <- [A] -> None
         head
         tail

Thực hiện:
- Lưu giá trị A.
- Chuyển tail sang tail.prev.
- Vì tail mới bằng None nên đặt head = None.
- Giảm size đi 1.

Sau khi xóa:

head = None
tail = None
size = 0

## 4. Danh sách đơn và danh sách đôi

| Thao tác | Danh sách đơn có head, tail | Danh sách đôi có head, tail | Ghi chú |
|---|---|---|---|
| add_first | O(1) | O(1) | Thêm node vào đầu |
| add_last | O(1) | O(1) | Có tail nên thêm cuối không cần duyệt |
| remove_first | O(1) | O(1) | Xóa node đầu |
| remove_last | O(n) | O(1) | Danh sách đơn phải tìm node đứng trước tail |
| In mới nhất trước | O(n) | O(n) | Danh sách đơn phải đảo hoặc tạo cách duyệt khác; danh sách đôi duyệt trực tiếp từ tail theo prev |

### Bộ nhớ thêm mỗi node

- Danh sách liên kết đơn: mỗi node lưu value và một con trỏ next.
- Danh sách liên kết đôi: mỗi node lưu value và hai con trỏ prev, next.
- Danh sách đôi tốn thêm bộ nhớ cho một con trỏ prev trên mỗi node.
- Đổi lại, danh sách đôi hỗ trợ duyệt hai chiều và xóa node cuối trong O(1) khi có tail.

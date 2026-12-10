# Phân tích lỗi: lịch sử nghe nhạc

## 1. Sau bốn lệnh add_last, prev của ZM004 và của ZM002 là gì?

Trong mã cũ, `add_last` chỉ nối `self.tail.next = node` mà không gán `node.prev`. Vì vậy `prev` của ZM004 là `None` và `prev` của ZM002 cũng là `None`.

## 2. Vì sao duyệt xuôi đủ bốn bài, duyệt ngược chỉ được một bài?

Duyệt xuôi bắt đầu từ `head` và đi theo `next`. Các liên kết `next` vẫn được nối đúng nên đi qua đủ ZM001, ZM002, ZM003, ZM004. Duyệt ngược bắt đầu từ `tail` (ZM004), nhưng `ZM004.prev` là `None`, nên vòng lặp dừng ngay và chỉ in được ZM004.

## 3. Dòng lệnh cần thêm trong add_last: ở nhánh nào, trước hay sau self.tail = node, vì sao?

Thêm `node.prev = self.tail` trong nhánh `else`, sau `self.tail.next = node` và trước `self.tail = node`. Cần lấy `self.tail` cũ làm node đứng trước node mới; nếu cập nhật `tail` trước thì sẽ mất tham chiếu đến node cuối cũ.

## 4. Sau khi sửa add_last, dòng "Bài đứng trước bài cũ nhất" in ra gì? Vì sao?

Nếu mới chỉ sửa `add_last` mà chưa sửa `remove_first`, dòng này in ra node ZM001 (dạng thông tin đối tượng Node), không còn là `None`. Vì `remove_first` cũ chuyển `head` sang ZM002 nhưng chưa xóa liên kết `prev` của ZM002, nên `head.prev` vẫn trỏ về ZM001 đã bị bỏ. Sau khi sửa đầy đủ `remove_first`, dòng này in `None`.

## 5. Lệnh cần thêm trong remove_first để head mới không còn liên kết về node đã bỏ

Sau khi chuyển `head = self.head.next`, nếu `head` mới khác `None` thì gán `self.head.prev = None`. Việc này cắt liên kết ngược từ head mới về node vừa bỏ.

## 6. Lịch sử một bài: sau remove_first thì head, tail là gì? Sửa thế nào?

Với mã cũ, khi xóa node duy nhất, `head` thành `None` nhưng `tail` vẫn trỏ đến node cũ. Cần kiểm tra sau khi cập nhật head: nếu `head is None` thì gán `tail = None`; nếu không rỗng thì đặt `head.prev = None`.

## 7. remove_first trên lịch sử trống: vì sao AttributeError? Kiểm tra gì, báo lỗi nào?

Khi danh sách trống, `self.head` là `None`; truy cập `self.head.value` tương đương truy cập thuộc tính `value` của `None`, gây `AttributeError`. Cần kiểm tra `if self.head is None` trước khi đọc value và báo `IndexError("lịch sử nghe đang trống")` theo yêu cầu.

## 8. Vì sao không báo lỗi mà kết quả vẫn sai? Phát hiện loại lỗi này bằng cách nào?

Chương trình không báo lỗi vì các thao tác trên tham chiếu vẫn hợp lệ về cú pháp và kiểu dữ liệu, nhưng liên kết con trỏ không đúng với logic hai chiều. Đây là lỗi logic. Cần kiểm thử kết quả thực tế bằng các trường hợp duyệt cả hai chiều, xóa đầu, xóa node duy nhất và xóa khi danh sách rỗng; có thể dùng các câu lệnh `assert` hoặc chạy bộ kiểm thử `pytest`.

# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bài đang đọc | Không có | `Đang đọc: <mã>` | Không có |
| 2. Mở bài | Chuỗi mã bài | `Đang đọc: <mã>` | Mã sai hoặc mở lại bài hiện tại: `Lỗi: <thông báo>` |
| 3. Quay lại | Không có | `Đang đọc: <mã>` | Không có lịch sử: `Lỗi: Không có bài để quay lại` |
| 4. Tiến tới | Không có | `Đang đọc: <mã>` | Không có bài tiến tới: `Lỗi: Không có bài để tiến tới` |
| 5. Xem lịch sử | Chọn 1 hoặc 2 trong menu phụ | Danh sách bài, ngăn cách bằng `, `; rỗng là `(trống)` | Lựa chọn phụ sai: `Lựa chọn không hợp lệ.` |
| 6. Thoát | Không có | `Cảm ơn bạn đã đọc VnExpress!` | Chọn menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `Reader`: `current=A100`, `back=deque(maxlen=5)`, `forward=[]`.
2. Mở bài hợp lệ: chuyển bài hiện tại vào `back`, đổi `current`, xóa `forward`.
3. Quay lại: chuyển `current` vào đỉnh `forward`, lấy bài gần nhất từ `back`.
4. Tiến tới: chuyển `current` vào `back`, lấy đỉnh `forward`.
5. Xem lịch sử chỉ đảo thứ tự hiển thị mà không thay đổi hai danh sách.

## 3. Trạng thái sau từng thao tác

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Ban đầu | A100 | `(rỗng)` | `(rỗng)` |
| Mở A201 | A201 | A100 | `(rỗng)` |
| Mở A202 | A202 | A100, A201 | `(rỗng)` |
| Quay lại | A201 | A100 | A202 |
| Quay lại | A100 | `(rỗng)` | A202, A201 |
| Tiến tới | A201 | A100 | A202 |

## 4. deque(maxlen) và Big-O

`list.pop(0)` dịch các phần tử còn lại về phía trước nên O(n), đồng thời dễ xóa nhầm khi danh sách quay lại được quản lý sai.
`deque(maxlen=5)` thêm ở cuối bằng O(1) và, khi đã đủ 5 phần tử, `append` tự xóa phần tử cũ nhất ở trái. `append/pop` ở hai đầu deque đều O(1).
`forward` dùng list làm ngăn xếp: `append` và `pop` ở cuối đều O(1). `history` tạo danh sách hiển thị bằng cách duyệt nên O(n), không làm thay đổi trạng thái gốc.

# Phân tích và thiết kế: tổng đài Mobifone

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | Không có | Danh sách số thứ tự, mã và số điện thoại; `Đang chờ: <n> cuộc gọi` | Hàng rỗng vẫn in `Đang chờ: 0 cuộc gọi` |
| 2. Có cuộc gọi đến | Chuỗi số điện thoại | `Đã xếp <mã> (<số>), vị trí <n>.` | Sai định dạng, số trùng đang chờ: `Lỗi: <thông báo>` |
| 3. Nhận cuộc gọi | Không có | `Đang nghe <mã> (<số>).` | Hàng rỗng: `Lỗi: Không có cuộc gọi đang chờ` |
| 4. Xem tiếp theo | Không có | `Tiếp theo: <mã> (<số>)` | Hàng rỗng: `Lỗi: hàng đợi rỗng` |
| 5. Thoát | Không có | `Tổng đài kết thúc ca trực. Tạm biệt!` | Chọn khác 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo hàng đợi mẫu bằng `make_queue()`.
2. In menu và đọc lựa chọn.
3. Gọi hàm nghiệp vụ tương ứng; bắt `ValueError`/`IndexError` và in tiền tố `Lỗi: `.
4. Với lựa chọn thoát, kết thúc vòng lặp; với lựa chọn khác, quay lại menu.

## 3. Sơ đồ head, tail

Ban đầu: `head=A -> CG001`, `tail=C -> CG003`.

Nhận lần 1: `head=B -> CG002`, `tail=C -> CG003`.

Nhận lần 2: `head=C -> CG003`, `tail=C -> CG003`.

Nhận lần 3: `head=None`, `tail=None`.

Cuộc gọi mới: tạo node mới, vì hàng rỗng gán cả `head` và `tail` vào node đó.

## 4. Big-O và so với list

`enqueue`, `dequeue`, `peek`, `is_empty`, `size` đều O(1). `head` cho phép lấy nhanh ở đầu; `tail` cho phép thêm nhanh ở cuối mà không duyệt.
`list.pop(0)` dịch toàn bộ các phần tử còn lại sang trái, nên O(n) cho mỗi cuộc gọi. Ngoài ra danh sách không bám rõ hai đầu hàng đợi. Hàng đợi liên kết giữ được cả hiệu quả và trạng thái rỗng nhất quán.

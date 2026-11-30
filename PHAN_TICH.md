# Phân tích và thiết kế: báo cáo cuối ca The Coffee House

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Ghi đơn mới | Chọn `1`, số thứ tự món `1-5`, số ly `1-20` | `Đã ghi TCHxxxx: <ly> ly <món>.` | Món ngoài khoảng in lỗi món; ly ngoài khoảng hoặc không phải số nguyên in lỗi ly; sổ giữ nguyên |
| Báo cáo cuối ca | Chọn `2` | Tổng ly/món, món bán chạy, tối đa 3 mã mới nhất | Sổ rỗng in `Ca này chưa có đơn nào.` |
| Tra cứu đơn | Chọn `3`, nhập mã đơn | `<mã>: <ly> ly <món>.` | Không phân biệt hoa/thường; không thấy in `Không tìm thấy đơn.` |
| Đo so sánh | Chọn `4` | Bảng thời gian bản cũ và bản mới cho n = 5000, 10000, 20000 | Lựa chọn menu chính sai không làm dừng chương trình |
| Thoát | Chọn `5` | `Đã chốt ca. Hẹn gặp lại!` | Lựa chọn ngoài `1-5` in thông báo menu sai |

Luồng menu chính lặp đến khi chọn `5`; mọi lỗi nhập đều được bắt và chương trình tiếp tục hỏi lại.

## 2. Các đoạn của report_slow

| Đoạn | Việc làm | Thao tác list | Số bước theo n, d | Big-O |
|---|---|---|---|---|
| Tìm danh sách món | Duyệt n đơn, nếu chưa có thì thêm món | `drinks + [drink]`: mỗi lần nối tạo list mới | n lần kiểm tra, tổng thao tác theo d có thể O(n*d+d²) | O(n*d+d²) |
| Tính món bán chạy | Duyệt d món, rồi duyệt lại n đơn cho từng món | Qua `drinks` và `orders`, không thay đổi list | d*n phép so sánh cộng d thao tác | O(n*d) |
| Tính tổng ly | Duyệt n đơn cộng số ly | Không dùng thao tác đổi kích thước list | n lần cộng | O(n) |
| Lấy đơn gần nhất | Duyệt n đơn rồi chèn mã vào đầu | `insert(0, ...)` dịch toàn list; `pop()` cắt phần cuối | n chèn + top hoặc n lần pop | O(n²) do dịch vị trí |

Khi n lớn, `insert(0, ...)` là thao tác kém nhất vì chèn đầu buộc dịch toàn danh sách. Hai vòng lặp danh sách món/đơn cũng làm bản cũ chậm khi d và n tăng. |

## 3. Thiết kế report_fast

`report_fast` duyệt sổ một lần bằng vòng lặp. Với mỗi đơn:

1. Cộng số ly vào `total`.
2. Tìm tên món trong danh sách duy nhất `drink_names`; nếu chưa có thì thêm tên và số ly ban đầu, nếu đã có thì cộng thêm ly vào mảng tổng tương ứng.
3. Sau duyệt, quét danh sách tên/tổng để chọn món có ly lớn nhất; nếu bằng nhau thì danh sách xuất hiện trước vẫn được giữ.
4. Lấy đúng `top` đơn cuối, tạo list mới theo thứ tự cũ-mới rồi đảo để mới nhất trước.

Mã giả:

names <- danh sách rỗng
cups_by_name <- danh sách rỗng
total <- 0
for order in orders:
    total <- total + order[2]
    tìm name trong names bằng vòng lặp
    nếu chưa có: thêm name và order[2]
    nếu có: cộng order[2] vào cups_by_name[index]
best_name <- None
best_cups <- 0
if top <= 0:
    recent <- []
else:
    recent <- mã từ phần cuối top đơn
    đảo recent để mã mới nhất đứng trước
return total, len(names), best_name, best_cups, recent

## 4. Big-O và số đo

| Bản | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| report_slow | O(n*d+n²+d²) trong trường hợp tổng quát | O(n+d) |
| report_fast | O(n*d+n) trong trường hợp tổng quát; d cố định 30 thực tế nên gần O(n) | O(d+top) |

Phiên bản Python, máy đo: Python 3.14.5.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 5.000 | 6.562 | 2.229 |
| 10.000 | 18.385 (x2.8) | 4.399 (x2.0) |
| 20.000 | 58.888 (x3.2) | 9.545 (x2.2) |

## Nghiên cứu mở rộng

Cách đo thời gian đáng tin:

`time.perf_counter()` dùng đồng hồ hiệu năng có độ phân giải cao và phù hợp đo khoảng thời gian ngắn. `timeit.repeat()` tự chạy nhiều lần, nhiều lượt lặp lại, giảm ảnh hưởng của bộ lập lịch. Nên đo kết quả nhiều lần; giá trị nhỏ nhất đại diện cho lần ít nhiễu nhất, trung vị đại diện cho xu hướng thường gặp. Trung vị ít bị ảnh hưởng bởi ngoại lệ hơn giá trị lớn nhất. Một lần đo có thể bị ngắt, GC hoặc lịch CPU làm chênh lệch.

| Cách đo | Nhỏ nhất | Lớn nhất | Trung vị |
|---|---|---|---|
| 20 lần perf_counter | 23.595 ms | 30.641 ms | 24.955 ms |
| timeit.repeat | 24.030 ms/lần | 25.160 ms/lần | 24.408 ms/lần |

Giải thích: các lần đo chênh nhau do bộ lập lịch, mức tải CPU, cache, garbage collection và nhiễu hệ thống. Vì hàm đo rất nhanh, sai số đồng hồ và trạng thái cache cũng đáng kể. Đo lặp và báo cáo phân bố giúp kết luận ổn định hơn.

Nguồn đã đọc:

1. Python documentation, `time.perf_counter`: https://docs.python.org/3/library/time.html#time.perf_counter
2. Python documentation, `timeit.repeat`: https://docs.python.org/3/library/timeit.html#timeit.repeat

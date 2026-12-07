# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input và output

Lộ trình là list tên điểm dừng; vị trí hiển thị bắt đầu từ 1, còn chỉ số trong
Python bắt đầu từ 0.

| Chức năng | Input | Kết quả khi hợp lệ | Trường hợp lỗi hoặc biên |
|---|---|---|---|
| Xem lộ trình | Không có | In các điểm theo dạng `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...` | Lộ trình rỗng: in `Lộ trình đang trống.` |
| Chèn điểm dừng | Vị trí từ 1 đến `n + 1`, tên dài 1–40 ký tự sau khi bỏ khoảng trắng đầu/cuối | Chèn tại chỗ; in `Đã chèn vào vị trí <i> (dịch <k> điểm).` | Vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`; vị trí ngoài khoảng: `Lỗi: Vị trí phải từ 1 đến <n+1>`; tên trống hoặc quá dài: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| Xóa điểm dừng | Vị trí từ 1 đến `n` | Xóa tại chỗ; in `Đã xóa <tên> (dịch <k> điểm).` | Vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`; vị trí ngoài khoảng, kể cả lộ trình rỗng: `Lỗi: Vị trí phải từ 1 đến <n>` |
| Đảo ngược | Không có | Đảo tại chỗ; in `Đã đảo ngược (<k> lần đổi chỗ).` | Lộ trình rỗng hoặc một điểm: không lỗi |
| Xoay từ điểm thứ k | `k` từ 1 đến `n` | Điểm thứ `k` thành điểm đầu; in `Đã xoay (<k> lần đổi chỗ).` | Vị trí không phải số nguyên hoặc ngoài khoảng: in lỗi tương ứng; `k = 1` giữ nguyên, `k = n` đưa điểm cuối lên đầu |
| Menu chính / phụ | Lựa chọn dạng số | Thực hiện chức năng đã chọn | Menu phụ hoặc số ngoài khoảng: `Lựa chọn không hợp lệ.`; ký tự không phải số ở menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

### Luồng chương trình

1. Tạo lộ trình mẫu bằng `make_route()` và lặp lại menu chính đến khi người dùng
   chọn thoát.
2. Đọc vị trí bằng `read_pos`. Nếu dữ liệu không phải số nguyên, chuyển lỗi thành
   `ValueError("Vị trí phải là số nguyên")`.
3. Gọi hàm nghiệp vụ cho thao tác chèn, xóa, đảo hoặc xoay. Bắt lỗi dữ liệu ở
   menu và in `Lỗi: <thông báo>`, không kết thúc chương trình.
4. Chọn 5 in lời chúc tài xế rồi kết thúc.

## 2. Số điểm phải dịch khi chèn và xóa

Với `n` điểm ban đầu, gọi `i` là vị trí chèn hoặc xóa, đánh số từ 1.

| Thao tác | Vị trí 1 | Vị trí giữa | Vị trí cuối | Độ phức tạp tệ nhất |
|---|---:|---:|---:|---|
| Chèn | `n` điểm | `n - i + 1` điểm, xấp xỉ `n/2` | 0 điểm (chèn tại `n + 1`) | `O(n)`; thêm cuối là `O(1)` trung bình |
| Xóa | `n - 1` điểm | `n - i` điểm | 0 điểm | `O(n)`; xóa cuối là `O(1)` |

Khi chèn, thêm một ô trống ở cuối rồi dịch từ phải sang trái để không ghi đè
điểm chưa xử lý. Khi xóa, dịch từ trái sang phải, lấy giá trị của ô kế tiếp rồi
xóa ô cuối.

## 3. Xoay lộ trình bằng ba lần đảo

Với 5 điểm mẫu và `k = 3`, chia list thành phần đầu `[A, B]` và phần sau
`[C, D, E]`. Các ký hiệu lần lượt là Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà,
Landmark 81 và Thảo Điền.

| Bước | Lộ trình sau bước |
|---|---|
| Ban đầu | `[A, B, C, D, E]` |
| Đảo đoạn đầu | `[B, A, C, D, E]` |
| Đảo đoạn sau | `[B, A, E, D, C]` |
| Đảo cả list | `[C, D, E, A, B]` |

Hai đoạn được đảo riêng trước, rồi đảo toàn list. Lần đảo cuối đảo thứ tự hai
đoạn và đảo ngược lại thứ tự bên trong từng đoạn, vì vậy kết quả là phần sau
theo thứ tự gốc, tiếp đến phần đầu theo thứ tự gốc.

Số lần đổi chỗ là
`floor((k-1)/2) + floor((n-k+1)/2) + floor(n/2)`, tức tổng số lần đổi chỗ của
ba đoạn đảo. Với 5 điểm và `k = 3`, số lần là `1 + 1 + 2 = 4`. Trường hợp `k = 1`
được giữ nguyên và không cần đổi chỗ. Thuật toán chạy `O(n)` thời gian, dùng
`O(1)` bộ nhớ phụ. Cắt lát để xoay cũng cần thời gian tuyến tính, nhưng phải tạo
list phụ chiếm `O(n)` bộ nhớ.

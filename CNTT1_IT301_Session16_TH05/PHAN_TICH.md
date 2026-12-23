# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| **1. Xem sản phẩm theo giá** (Menu phụ chọn thuật toán) | Chọn số `1`, `2`, hoặc `3` (`str`/`int`) tương ứng với `selection`, `bubble`, `insertion` | Danh sách sản phẩm xếp giá tăng dần theo định dạng `<mã> \| <tên> \| <giá> nghìn` và dòng `Số phép so sánh: <số>` | - Sai lựa chọn menu phụ: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`<br>- Gọi trực tiếp hàm `sort_products` với tên thuật toán sai: `Thuật toán phải là selection, bubble hoặc insertion` |
| **2. Thêm sản phẩm** | - `code` (`str`): mã dạng `DMX` + 3 chữ số<br>- `name` (`str`): tên sản phẩm<br>- `price_text` (`str`): giá tiền | `Đã thêm <mã>` (ví dụ: `Đã thêm DMX115`), thêm `[code, name, price]` vào list gốc | - `Lỗi: Tên sản phẩm không được để trống`<br>- `Lỗi: Mã phải có dạng DMX và 3 chữ số`<br>- `Lỗi: Mã đã có: <mã>`<br>- `Lỗi: Giá phải là số nguyên từ 10 đến 100000` |
| **3. Đo thời gian ba thuật toán** | Không cần nhập thêm (mặc định đo với `SIZE = (500, 1000, 2000)`, mỗi `n` tạo dữ liệu ngẫu nhiên với `random.Random(5)`) | Bảng tiêu đề `n \| selection (ms) \| bubble (ms) \| insertion (ms)` và các dòng số đo làm tròn 1 chữ số thập phân | Không có bẫy nhập liệu trực tiếp |
| **4. Thoát** | Chọn `4` (`str`/`int`) ở menu chính | `Tạm biệt!` và kết thúc chương trình | Sai lựa chọn menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo danh sách `product` bằng `make_products()` (5 sản phẩm mẫu ban đầu).
2. Vào vòng lặp `while True`:
   - In menu chính gồm 4 chức năng (`show_menu()`).
   - Nhận lựa chọn của người dùng:
     - **Nếu chọn `1` (Xem sản phẩm theo giá):**
       - Hiển thị menu phụ: `1. Selection`, `2. Bubble`, `3. Insertion`.
       - Nếu nhập sai (không phải số hoặc ngoài `1..3`): in `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3."` rồi quay lại menu chính.
       - Nếu nhập đúng: gọi `sort_products(product, algorithm)` trả về `(list mới đã xếp, số phép so sánh)`. List gốc `product` không bị thay đổi. In từng sản phẩm và dòng `Số phép so sánh: <số>`.
     - **Nếu chọn `2` (Thêm sản phẩm):**
       - Nhập `code`, `name`, `price`.
       - Gọi `add_product(product, code, name, price)` trong khối `try/except ValueError`.
       - Hợp lệ: thêm vào `product` và in `Đã thêm <mã>`.
       - Không hợp lệ: bắt `ValueError` và in `Lỗi: <thông báo>`.
     - **Nếu chọn `3` (Đo thời gian ba thuật toán):**
       - Gọi `bench((500, 1000, 2000))`. Với mỗi `n`, khởi tạo `rng = random.Random(5)`, sinh `n` sản phẩm giá ngẫu nhiên trong `[10, 100000]`, đo 1 lần cho mỗi thuật toán bằng `timeit.timeit(..., number=1)`.
       - In bảng kết quả theo mili giây (`ms`).
     - **Nếu chọn `4` (Thoát):**
       - In `Tạm biệt!` và `break` khỏi vòng lặp.
     - **Các trường hợp khác (chữ hoặc số ngoài `1..4`):**
       - In `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."` rồi tiếp tục vòng lặp.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Dữ liệu ban đầu từ `make_products()` (chỉ xét giá `prod[k][2]` để dễ theo dõi):
`[("DMX104", 1290), ("DMX101", 690), ("DMX107", 890), ("DMX102", 690), ("DMX110", 2190)]`
=> Dãy giá ban đầu: **`[1290, 690, 890, 690, 2190]`** (`n = 5`)

### a) Selection Sort
- **Lượt `i = 0`** (so với `j = 1, 2, 3, 4` -> **4 phép so sánh**):
  - `idx = 0` (`1290`). So với `j=1` (`690`) -> `idx=1`. So với `j=2` (`890`), `j=3` (`690`), `j=4` (`2190`) -> giữ `idx=1`.
  - Hoán đổi `i=0` và `idx=1`: **`[690(101), 1290(104), 890(107), 690(102), 2190(110)]`**
- **Lượt `i = 1`** (so với `j = 2, 3, 4` -> **3 phép so sánh**):
  - `idx = 1` (`1290`). So với `j=2` (`890`) -> `idx=2`. So với `j=3` (`690`) -> `idx=3`. So với `j=4` (`2190`) -> giữ `idx=3`.
  - Hoán đổi `i=1` và `idx=3`: **`[690(101), 690(102), 890(107), 1290(104), 2190(110)]`**
- **Lượt `i = 2`** (so với `j = 3, 4` -> **2 phép so sánh**):
  - `idx = 2` (`890`). Không có phần tử nào nhỏ hơn -> giữ nguyên.
- **Lượt `i = 3`** (so với `j = 4` -> **1 phép so sánh**):
  - `idx = 3` (`1290`). So với `j=4` (`2190`) -> giữ nguyên.
- **Kết quả:** `DMX101, DMX102, DMX107, DMX104, DMX110` | **Tổng số phép so sánh: `4 + 3 + 2 + 1 = 10`** (luôn bằng $\frac{n(n-1)}{2}$).

### b) Bubble Sort (có cờ `swapped`)
- **Lượt `i = 0`** (`j = 0, 1, 2, 3` -> **4 phép so sánh**):
  - `j=0`: `1290 > 690` -> đổi chỗ: `[690(101), 1290(104), 890(107), 690(102), 2190(110)]`
  - `j=1`: `1290 > 890` -> đổi chỗ: `[690(101), 890(107), 1290(104), 690(102), 2190(110)]`
  - `j=2`: `1290 > 690` -> đổi chỗ: `[690(101), 890(107), 690(102), 1290(104), 2190(110)]`
  - `j=3`: `1290 > 2190` (Sai). Có `swapped = True`.
- **Lượt `i = 1`** (`j = 0, 1, 2` -> **3 phép so sánh**):
  - `j=0`: `690 > 890` (Sai).
  - `j=1`: `890 > 690` -> đổi chỗ: `[690(101), 690(102), 890(107), 1290(104), 2190(110)]`
  - `j=2`: `890 > 1290` (Sai). Có `swapped = True`.
- **Lượt `i = 2`** (`j = 0, 1` -> **2 phép so sánh**):
  - `j=0`: `690 > 690` (Sai).
  - `j=1`: `690 > 890` (Sai).
  - Không có lần đổi chỗ nào (`swapped = False`) -> `break` dừng sớm.
- **Kết quả:** `DMX101, DMX102, DMX107, DMX104, DMX110` | **Tổng số phép so sánh: `4 + 3 + 2 = 9`**.

### c) Insertion Sort
- **`i = 1`**, `key = 690(101)`:
  - So với `j=0` (`1290 > 690`, Đúng) -> dịch `1290` sang phải, `j = -1` dừng -> chèn vào `0`. (**1 phép so sánh**)
  - Mảng: `[690(101), 1290(104), 890(107), 690(102), 2190(110)]`
- **`i = 2`**, `key = 890(107)`:
  - So với `j=1` (`1290 > 890`, Đúng) -> dịch `1290` sang phải.
  - So với `j=0` (`690 > 890`, Sai) -> `break` -> chèn vào `1`. (**2 phép so sánh**)
  - Mảng: `[690(101), 890(107), 1290(104), 690(102), 2190(110)]`
- **`i = 3`**, `key = 690(102)`:
  - So với `j=2` (`1290 > 690`, Đúng) -> dịch `1290`.
  - So với `j=1` (`890 > 690`, Đúng) -> dịch `890`.
  - So với `j=0` (`690 > 690`, Sai) -> `break` -> chèn vào `1`. (**3 phép so sánh**)
  - Mảng: `[690(101), 690(102), 890(107), 1290(104), 2190(110)]`
- **`i = 4`**, `key = 2190(110)`:
  - So với `j=3` (`1290 > 2190`, Sai) -> `break` -> giữ nguyên ở `4`. (**1 phép so sánh**)
- **Kết quả:** `DMX101, DMX102, DMX107, DMX104, DMX110` | **Tổng số phép so sánh: `1 + 2 + 3 + 1 = 7`**.

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 66.6 | 88.8 | 39.7 |
| 1000 | 210.4 | 401.8 | 213.9 |
| 2000 | 990.9 | 1353.8 | 681.1 |



Phiên bản Python, máy đo: Python 14.5, Windows 10

## 5. Nhận xét

- **Về số phép so sánh:**
  - `selection` luôn thực hiện đúng $\frac{n(n-1)}{2}$ phép so sánh bất kể dữ liệu đã xếp hay chưa (với `n=5` là `10`, `n=100` là `4950`).
  - `bubble` (có cờ `swapped`) và `insertion` tối ưu tốt khi dữ liệu đã sắp xếp sẵn (chỉ mất $n-1$ phép so sánh, tức $O(n)$). Trong trường hợp xấu nhất (dữ liệu đảo ngược), cả ba đều thực hiện $\frac{n(n-1)}{2}$ phép so sánh ($O(n^2)$).
  - Trên 5 sản phẩm mẫu, `insertion` tốn ít phép so sánh nhất (`7`), tiếp theo là `bubble` (`9`) và `selection` (`10`).
- **Về thời gian chạy thực tế:**
  - Khi kích thước dữ liệu `n` tăng gấp đôi (từ `500` lên `1000`, hoặc `1000` lên `2000`), thời gian chạy của cả ba thuật toán đều tăng xấp xỉ **4 lần** vì độ phức tạp trung bình trên dữ liệu ngẫu nhiên đều là $O(n^2)$.
  - `bubble` thường chậm nhất vì phải thực hiện nhiều phép hoán đổi phần tử trong vòng lặp trong. `selection` có ít phép hoán đổi nhất (tối đa $n-1$ lần) nên thường nhanh hơn `bubble`, trong khi `insertion` rất hiệu quả với mảng nhỏ hoặc dữ liệu gần như đã sắp xếp.
# PHÂN TÍCH VÀ THIẾT KẾ: TRA CỨU HÀNG LOẠT MÃ VẬN ĐƠN GHN

## 1. Phân tích Input / Output

| Hàm | Đầu vào | Đầu ra bình thường | Trường hợp đặc biệt |
|---|---|---|---|
| `normalize` | `code: str` | Chuỗi đã bỏ khoảng trắng hai đầu và chuyển thành chữ hoa | Chuỗi chỉ có khoảng trắng trả về chuỗi rỗng |
| `is_strictly_sorted` | `codes: list[str]` | `True` nếu danh sách tăng dần nghiêm ngặt | List rỗng hoặc một phần tử trả `True`; sai thứ tự hoặc trùng trả `False` |
| `find_code` | `codes: list[str]`, `code: str` | `(vị trí, số bước)` nếu tìm thấy | `(None, số bước)` nếu không tìm thấy; list rỗng trả `(None, 0)` |
| `lookup_report` | `codes: list[str]`, `queries: list[str]` | Danh sách các dòng kết quả và dòng tổng | Danh sách sai thứ tự hoặc trùng chỉ trả thông báo; mã rỗng bị bỏ qua |

### Quy định đầu vào và đầu ra của lookup_report

- `codes`: Danh sách mã vận đơn đã được sắp xếp tăng dần nghiêm ngặt.
- `queries`: Danh sách mã nhân viên muốn tra cứu.
- Mỗi mã truy vấn được chuẩn hóa bằng `normalize()` trước khi tìm.
- Mã rỗng sau chuẩn hóa in `(trống): bỏ qua`.
- Mã tìm thấy in vị trí và số bước nhị phân.
- Mã không tìm thấy in `không có` và số bước nhị phân.
- Dòng cuối thống kê số lượt tra, tổng bước nhị phân và tổng bước tuần tự.

Nếu `codes` sai thứ tự hoặc có mã trùng, hàm trả về đúng một dòng:

`Danh sách mã chưa xếp tăng dần hoặc có mã trùng`

Không thực hiện tra cứu trong trường hợp này.

---

## 2. Giải thuật tìm kiếm nhị phân find_code

Sử dụng tìm kiếm nhị phân vì danh sách mã đã được sắp xếp tăng dần.

Các bước thực hiện:

- B1: Khởi tạo `left = 0`.
- B2: Khởi tạo `right = len(codes) - 1`.
- B3: Khởi tạo biến đếm `steps = 0`.
- B4: Kiểm tra điều kiện `left <= right`. Nếu sai thì trả về `(None, steps)`.
- B5: Tính vị trí giữa `mid = (left + right) // 2`.
- B6: Tăng `steps` lên 1 vì đã xét `codes[mid]`.
- B7: Nếu `codes[mid] == code`, trả về `(mid, steps)`.
- B8: Nếu `codes[mid] < code`, tìm tiếp bên phải bằng cách cập nhật `left = mid + 1`.
- B9: Ngược lại, tìm tiếp bên trái bằng cách cập nhật `right = mid - 1`.
- B10: Quay lại B4 cho đến khi tìm thấy hoặc hết phạm vi tìm kiếm.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Khởi tạo left, right, steps]
    B --> C{left <= right?}
    C -- Không --> D[Trả về None, steps]
    C -- Có --> E[Tính mid]
    E --> F[Tăng steps lên 1]
    F --> G{codes[mid] == code?}
    G -- Có --> H[Trả về mid, steps]
    G -- Không --> I{codes[mid] < code?}
    I -- Có --> J[left = mid + 1]
    I -- Không --> K[right = mid - 1]
    J --> C
    K --> C
    D --> L([Kết thúc])
    H --> L
```

---

## 3. Chạy tay tìm mã GH10230

Danh sách mã sử dụng:

| Chỉ số | Mã vận đơn |
|---:|---|
| 0 | GH10021 |
| 1 | GH10047 |
| 2 | GH10050 |
| 3 | GH10088 |
| 4 | GH10150 |
| 5 | GH10200 |
| 6 | GH10210 |
| 7 | GH10230 |

Tiến hành tìm kiếm mã `GH10230` bằng thuật toán tìm kiếm nhị phân.

| Lần | left | right | mid | steps | Kết quả so sánh | Cập nhật |
|---:|---:|---:|---:|---:|---|---|
| 1 | 0 | 7 | 3 | 1 | GH10088 < GH10230 | left = 4 |
| 2 | 4 | 7 | 5 | 2 | GH10200 < GH10230 | left = 6 |
| 3 | 6 | 7 | 6 | 3 | GH10210 < GH10230 | left = 7 |
| 4 | 7 | 7 | 7 | 4 | GH10230 = GH10230 | Tìm thấy |

Kết quả:

`(7, 4)`

Mã vận đơn nằm ở vị trí 7 và thuật toán thực hiện 4 bước tìm kiếm.

---

## 4. Vì sao chỉ kiểm tra thứ tự một lần?

Tìm kiếm nhị phân chỉ hoạt động chính xác khi danh sách được sắp xếp tăng dần.

Vì vậy, trước khi tra cứu, chương trình gọi `is_strictly_sorted(codes)` để kiểm tra toàn bộ danh sách.

### Cách 1: Kiểm tra một lần

- Duyệt danh sách một lần khi bắt đầu.
- Chi phí kiểm tra là O(n).
- Sau đó thực hiện q lượt tìm kiếm nhị phân.
- Tổng chi phí là O(n + q log n).

Với n = 100.000, chương trình cần tối đa 99.999 phép so sánh để kiểm tra thứ tự.

### Cách 2: Kiểm tra trong từng lượt

Nếu mỗi lượt tra lại kiểm tra toàn bộ danh sách:

- Một lần kiểm tra tốn O(n).
- Có q lượt nên chi phí kiểm tra là O(q * n).
- Chưa tính chi phí tìm kiếm nhị phân.

Với n = 100.000 và q = 10.000:

- Kiểm tra một lần: tối đa 99.999 phép so sánh.
- Kiểm tra từng lượt: tối đa khoảng 999.990.000 phép so sánh.

Do đó, kiểm tra một lần khi bắt đầu sẽ tiết kiệm thời gian hơn rất nhiều.

---

## 5. Bộ dữ liệu kiểm thử và kết quả chạy thật

Các bộ dữ liệu được lập để kiểm tra các trường hợp thường gặp, trường hợp biên và dữ liệu lớn.

### Bộ 1: Mã viết khác kiểu

**Đầu vào:**

```python
codes = [
    "GH10021", "GH10047", "GH10050", "GH10088",
    "GH10150", "GH10200", "GH10210", "GH10230"
]

queries = [
    " gh10088 ", "GH10021", "GH10230",
    "GH10100", "  "
]
```

**Kết quả mong đợi:**

```text
GH10088: vị trí 3, 1 bước
GH10021: vị trí 0, 3 bước
GH10230: vị trí 7, 4 bước
GH10100: không có, 3 bước
(trống): bỏ qua
Tổng: 4 lượt, 11 bước nhị phân, 21 bước tuần tự
```

**Kết quả chạy thật:**

| Nội dung kiểm tra | Kết quả chạy thật |
|---|---|
| Chuẩn hóa mã chữ thường và khoảng trắng | Đạt |
| Tìm GH10088 | Vị trí 3, 1 bước |
| Tìm GH10021 | Vị trí 0, 3 bước |
| Tìm GH10230 | Vị trí 7, 4 bước |
| Tra GH10100 không tồn tại | Không có, 3 bước |
| Bỏ qua mã chỉ chứa khoảng trắng | `(trống): bỏ qua` |
| Tổng số lượt và số bước | 4 lượt, 11 bước nhị phân, 21 bước tuần tự |

Kết quả chạy thật: Đạt, các vị trí và số bước trùng với kết quả mong đợi khi chạy chương trình.

Bài kiểm thử xác nhận: `test_chuan_hoa_va_bao_cao_mau` – PASSED.

### Bộ 2: Danh sách sai thứ tự

**Đầu vào:**

```python
codes = ["GH10047", "GH10021"]
queries = ["GH10021"]
```

**Kết quả mong đợi:**

```python
["Danh sách mã chưa xếp tăng dần hoặc có mã trùng"]
```

**Kết quả chạy thật:**

| Nội dung kiểm tra | Kết quả chạy thật |
|---|---|
| Phát hiện danh sách sai thứ tự | Trả về thông báo lỗi |
| Thực hiện tra cứu | Không thực hiện |

Kết quả chạy thật: Đạt, danh sách sai thứ tự được phát hiện và hàm chỉ trả về thông báo lỗi.

Bài kiểm thử xác nhận: `test_danh_sach_khong_tang_ngat_hoac_trung` – PASSED.

### Bộ 3: Danh sách có mã trùng

**Đầu vào:**

```python
codes = ["GH10021", "GH10021"]
queries = ["GH10021"]
```

**Kết quả mong đợi:**

```python
["Danh sách mã chưa xếp tăng dần hoặc có mã trùng"]
```

**Kết quả chạy thật:**

| Nội dung kiểm tra | Kết quả chạy thật |
|---|---|
| Phát hiện mã vận đơn trùng | Trả về thông báo lỗi |
| Thực hiện tra cứu | Không thực hiện |

Kết quả chạy thật: Đạt, chương trình phát hiện mã trùng và không thực hiện tra cứu.

Bài kiểm thử xác nhận: `test_danh_sach_khong_tang_ngat_hoac_trung` – PASSED.

### Bộ 4: Danh sách mã rỗng

**Đầu vào:**

```python
codes = []
queries = ["GH10021"]
```

**Kết quả mong đợi:**

```text
GH10021: không có, 0 bước
Tổng: 1 lượt, 0 bước nhị phân, 0 bước tuần tự
```

**Kết quả chạy thật:**

| Nội dung kiểm tra | Kết quả chạy thật |
|---|---|
| Tra cứu khi danh sách mã rỗng | Không có, 0 bước |
| Tổng số lượt tra | 1 lượt |
| Tổng số bước nhị phân | 0 bước |
| Tổng số bước tuần tự | 0 bước |
| Lỗi chỉ số | Không xảy ra |

Kết quả chạy thật: Đạt, danh sách rỗng được xử lý đúng và không xảy ra lỗi chỉ số.

Bài kiểm thử xác nhận: `test_danh_sach_ma_rong_va_danh_sach_tra_rong` – PASSED.

### Bộ 5: Danh sách truy vấn rỗng

**Đầu vào:**

```python
codes = ["GH10021", "GH10050"]
queries = []
```

**Kết quả mong đợi:**

```text
Tổng: 0 lượt, 0 bước nhị phân, 0 bước tuần tự
```

**Kết quả chạy thật:**

| Nội dung kiểm tra | Kết quả chạy thật |
|---|---|
| Số lượt tra cứu | 0 lượt |
| Tổng số bước nhị phân | 0 bước |
| Tổng số bước tuần tự | 0 bước |
| Dòng tổng | Được tạo đúng |

Kết quả chạy thật: Đạt, danh sách truy vấn rỗng vẫn trả về đúng dòng tổng.

Bài kiểm thử xác nhận: `test_danh_sach_ma_rong_va_danh_sach_tra_rong` – PASSED.

### Bộ 6: Kiểm tra các trường hợp biên

**Đầu vào:**

```python
codes = [
    "GH10021", "GH10047", "GH10050", "GH10088",
    "GH10150", "GH10200", "GH10210", "GH10230"
]

queries = [
    "GH10021",
    "GH10230",
    "GH10000",
    "GH99999"
]
```

**Kết quả mong đợi:**

```text
GH10021: vị trí 0, 3 bước
GH10230: vị trí 7, 4 bước
GH10000: không có, 3 bước
GH99999: không có, 4 bước
Tổng: 4 lượt, 14 bước nhị phân, 25 bước tuần tự
```

**Kết quả chạy thật:**

| Nội dung kiểm tra | Kết quả chạy thật |
|---|---|
| Tìm mã đầu danh sách | Chưa chạy riêng |
| Tìm mã cuối danh sách | Chưa chạy riêng |
| Tìm mã nhỏ hơn mã đầu | Chưa chạy riêng |
| Tìm mã lớn hơn mã cuối | Chưa chạy riêng |
| Tổng số bước | Chưa chạy riêng |

Kết quả chạy thật: Chưa có log chạy riêng cho toàn bộ bộ dữ liệu này. Không sử dụng kết quả mong đợi thay cho kết quả chạy thật.

### Bộ 7: Dữ liệu lớn

**Đầu vào:**

- 100.000 mã vận đơn đã sắp xếp.
- 10.000 lượt tra cứu.
- Bao gồm mã đầu, mã cuối, mã nhỏ hơn mã đầu và mã lớn hơn mã cuối.

**Kết quả mong đợi:**

- Mỗi lượt tìm kiếm cần tối đa khoảng 17 bước nhị phân.
- Chương trình hoàn thành trong 2 giây theo yêu cầu kiểm thử.

**Kết quả chạy thật:**

| Nội dung kiểm tra | Kết quả chạy thật |
|---|---|
| Số mã vận đơn | Chưa đo |
| Số lượt tra cứu | Chưa đo |
| Tổng số bước nhị phân | Chưa đo |
| Thời gian thực hiện | Chưa đo |

Kết quả chạy thật: Chưa chạy kiểm thử dữ liệu lớn trên máy. Cần thực hiện riêng để xác nhận thời gian thực tế.

---

## 6. Tổng hợp kết quả chạy pytest

### 6.1. Môi trường kiểm thử

| Thành phần | Kết quả |
|---|---|
| Hệ điều hành | Windows (win32) |
| Python | 3.14.5 |
| Pytest | 9.2.0 |
| Tổng số bài kiểm thử | 5 |
| Số bài thành công | 5 |
| Số bài thất bại | 0 |
| Thời gian chạy | 0.08 giây |

### 6.2. Bảng kết quả chạy thật

| STT | Tên bài kiểm thử | Nội dung | Kết quả chạy thật |
|---|---|---|---|
| 1 | `test_kiem_tra_tang_ngat_va_ma_trung` | Kiểm tra danh sách tăng nghiêm ngặt và mã trùng | PASSED |
| 2 | `test_tim_nhi_phan_va_dem_buoc` | Kiểm tra tìm kiếm nhị phân và số bước | PASSED |
| 3 | `test_chuan_hoa_va_bao_cao_mau` | Kiểm tra chuẩn hóa mã và báo cáo mẫu | PASSED |
| 4 | `test_danh_sach_khong_tang_ngat_hoac_trung` | Kiểm tra danh sách sai thứ tự và mã trùng | PASSED |
| 5 | `test_danh_sach_ma_rong_va_danh_sach_tra_rong` | Kiểm tra danh sách mã rỗng và truy vấn rỗng | PASSED |
| **Tổng** | **5 bài kiểm thử** | **5 thành công, 0 thất bại** | **5 passed** |

### 6.3. Lệnh chạy kiểm thử

Lệnh thực hiện:

```powershell
python -m pytest -v ss21/bai9/test_tra_cuu_hang_loat.py
```

Kết quả thực tế trên terminal:

```text
test_kiem_tra_tang_ngat_va_ma_trung PASSED
test_tim_nhi_phan_va_dem_buoc PASSED
test_chuan_hoa_va_bao_cao_mau PASSED
test_danh_sach_khong_tang_ngat_hoac_trung PASSED
test_danh_sach_ma_rong_va_danh_sach_tra_rong PASSED

5 passed, 1 warning in 0.08s
```

### 6.4. Đánh giá

Cả 5 bài kiểm thử đều chạy thành công.

Các chức năng đã được kiểm tra:

- Kiểm tra danh sách tăng dần nghiêm ngặt.
- Phát hiện mã vận đơn bị trùng.
- Tìm kiếm nhị phân và đếm số bước.
- Chuẩn hóa mã vận đơn trước khi tìm kiếm.
- Tạo báo cáo cho nhiều lượt tra cứu.
- Xử lý danh sách mã rỗng.
- Xử lý danh sách truy vấn rỗng.

Một cảnh báo `PytestRemovedIn10Warning` xuất hiện từ plugin `anyio`. Đây là cảnh báo tương thích phiên bản plugin, không phải lỗi trong chương trình.

Kết quả kiểm thử: 5/5 bài đạt, không có bài thất bại.

Lưu ý: Kết quả 5/5 là kết quả của file pytest đã chạy. Bộ dữ liệu B6 và B7 chưa được xác nhận bằng lần chạy riêng.

---

## 7. Phân tích độ phức tạp

### 7.1. Hàm normalize

Hàm thực hiện bỏ khoảng trắng hai đầu và chuyển chuỗi thành chữ hoa.

- Thời gian: O(k), với k là độ dài chuỗi mã.
- Bộ nhớ phụ: O(k) do tạo chuỗi mới.

### 7.2. Hàm is_strictly_sorted

Duyệt danh sách từ phần tử thứ hai đến hết danh sách.

- Trường hợp tốt nhất: O(1), nếu phát hiện sai ngay ở cặp đầu.
- Trường hợp xấu nhất: O(n).
- Bộ nhớ phụ: O(1).

### 7.3. Hàm find_code

Mỗi lần lặp giảm phạm vi tìm kiếm còn khoảng một nửa.

- Trường hợp tốt nhất: O(1), nếu tìm thấy ngay ở giữa.
- Trường hợp trung bình: O(log n).
- Trường hợp xấu nhất: O(log n).
- Bộ nhớ phụ: O(1).

### 7.4. Hàm lookup_report

Gồm các công việc chính:

1. Kiểm tra danh sách tăng dần: O(n).
2. Chuẩn hóa và tra q mã: O(q * (k + log n)).
3. Tạo danh sách báo cáo: O(q).

Nếu độ dài mã k được xem là giới hạn nhỏ và không đổi, tổng thời gian có thể viết gọn:

`O(n + q log n)`

Bộ nhớ phụ:

`O(q)` để lưu các dòng báo cáo, chưa tính bộ nhớ tạo chuỗi kết quả.

### 7.5. So sánh tìm kiếm nhị phân và tìm kiếm tuần tự

Với n = 100.000 và q = 10.000:

**Tìm kiếm nhị phân:**

- Mỗi lượt tối đa khoảng 17 bước.
- Tổng tối đa khoảng 170.000 bước.

**Tìm kiếm tuần tự:**

- Trường hợp xấu nhất: 100.000 bước/lượt.
- Tổng xấu nhất: 1.000.000.000 bước.
- Trung bình nếu vị trí phân bố đều: khoảng 50.000 bước/lượt.
- Tổng trung bình: khoảng 500.000.000 bước.

Như vậy, tìm kiếm nhị phân giảm đáng kể số lần xét phần tử so với tìm kiếm tuần tự khi danh sách đã được sắp xếp.

# Phân tích và thiết kế: tra cứu hàng loạt mã vận đơn

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `is_strictly_sorted` | `codes`: `list[str]` (danh sách mã vận đơn) | `True` nếu mỗi mã nhỏ hơn hẳn mã đứng sau (tăng dần, không trùng) | `False` nếu sai thứ tự hoặc có mã trùng. List rỗng hoặc 1 phần tử trả về `True` |
| `find_code` | `codes`: `list[str]` (đã tăng ngặt); `code`: `str` (đã chuẩn hóa) | `(vị trí, số bước)` với `vị trí` là chỉ số `int` tìm thấy và `số bước` là số lần xét `codes[mid]` | `(None, số bước)` nếu không tìm thấy. List rỗng trả về `(None, 0)` |
| `lookup_report` | `codes`: `list[str]`; `queries`: `list[str]` (mã cần tra, có thể chưa chuẩn hóa) | `list[str]` gồm từng dòng kết quả lượt tra và dòng cuối `Tổng: <số lượt> lượt, <tổng bước nhị phân> bước nhị phân, <tổng bước tuần tự> bước tuần tự.` | List mã sai thứ tự hoặc trùng chỉ trả `['Danh sách mã chưa xếp tăng dần hoặc có mã trùng']`. Mã rỗng sau chuẩn hóa in `(trống): bỏ qua` và không tính lượt. List mã rỗng trả `không có, 0 bước`. List tra rỗng chỉ trả dòng tổng với 0 lượt |

## 2. Giải thuật find_code và lưu đồ

Sử dụng tìm kiếm nhị phân trên danh sách đã sắp xếp tăng dần nghiêm ngặt:

- B1: Khởi tạo `left = 0`, `right = len(codes) - 1`, `steps = 0`.
- B2: Kiểm tra điều kiện `left <= right`. Nếu sai thì chuyển sang B7.
- B3: Tính chỉ số giữa `mid = (left + right) // 2`.
- B4: Tăng `steps` lên 1 (tính cả lần tìm thấy `codes[mid]`).
- B5: Nếu `codes[mid] == code` thì trả về `(mid, steps)` và kết thúc.
- B6: Nếu `codes[mid] < code` thì cập nhật `left = mid + 1`, ngược lại cập nhật `right = mid - 1`. Quay lại B2.
- B7: Trả về `(None, steps)` và kết thúc.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Khởi tạo left = 0, right = len - 1, steps = 0]
    B --> C{left <= right?}
    C -- Không --> D[Trả None, steps]
    C -- Có --> E[mid = left + right // 2]
    E --> F[steps = steps + 1]
    F --> G{codes[mid] == code?}
    G -- Có --> H[Trả mid, steps]
    G -- Không --> I{codes[mid] < code?}
    I -- Có --> J[left = mid + 1]
    I -- Không --> K[right = mid - 1]
    J --> C
    K --> C
    D --> L([Kết thúc])
    H --> L
```

## 3. Chạy tay tra GH10230


| Lần lặp | `left` | `right` | `mid` | `steps` | So sánh `codes[mid]` với `GH10230` | Cập nhật |
|---|---|---|---|---|---|---|
| 1 | 0 | 7 | 3 | 1 | `codes[3] < GH10230` | `left = 4` |
| 2 | 4 | 7 | 5 | 2 | `codes[5] < GH10230` | `left = 6` |
| 3 | 6 | 7 | 6 | 3 | `codes[6] < GH10230` | `left = 7` |
| 4 | 7 | 7 | 7 | 4 | `codes[7] == GH10230` | Trả `(7, 4)` |

## 4. Kiểm tra thứ tự một lần hay từng lượt

- **Kiểm tra một lần khi nạp (`is_strictly_sorted` đầu `lookup_report`):** Duyệt danh sách mã 1 lần, chi phí `O(n)`. Với `n = 100.000`, tối đa `99.999` phép so sánh rồi dùng cho toàn bộ `q` lượt tra.
- **Kiểm tra trong từng lượt tra:** Mỗi lượt trong `q` lượt lại duyệt `n` mã, chi phí `O(q * n)`. Với `n = 100.000` và `q = 10.000`, riêng kiểm tra tốn khoảng `1.000.000.000` phép so sánh, dễ vượt giới hạn 2 giây.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Bẫy 1 (khác kiểu chữ/khoảng trắng): `codes` = 8 mã tăng ngặt, `queries` = `[" gh10088 ", "GH10021", "GH10230", "GH10100", "  "]` | In mã đã chuẩn hóa, dòng trống bỏ qua; `Tổng: 4 lượt, 11 bước nhị phân, 21 bước tuần tự` | Chưa kiểm chứng trực tiếp trên máy (cần chạy `python tra_cuu_hang_loat.py` và `pytest -q`) |
| Bẫy 2 (sai thứ tự): `codes` = `["GH10047", "GH10021"]`, `queries` = `["GH10021"]` | `['Danh sách mã chưa xếp tăng dần hoặc có mã trùng']` | Chưa kiểm chứng trực tiếp trên máy |
| Bẫy 2 (trùng mã): `codes` = `["GH10021", "GH10021"]`, `queries` = `["GH10021"]` | `['Danh sách mã chưa xếp tăng dần hoặc có mã trùng']` | Chưa kiểm chứng trực tiếp trên máy |
| Bẫy 3 (list mã rỗng): `codes` = `[]`, `queries` = `["GH10021"]` | `['GH10021: không có, 0 bước', 'Tổng: 1 lượt, 0 bước nhị phân, 0 bước tuần tự']` | Chưa kiểm chứng trực tiếp trên máy |
| Bẫy 3 (list tra rỗng): `codes` = `["GH10021", "GH10050"]`, `queries` = `[]` | `['Tổng: 0 lượt, 0 bước nhị phân, 0 bước tuần tự']` | Chưa kiểm chứng trực tiếp trên máy |
| Bẫy 4 & Bẫy 5 (biên và dữ liệu lớn): `n = 100.000` mã tăng ngặt, `q = 10.000` lượt (mã đầu, mã cuối, nhỏ hơn min, lớn hơn max) | Xong trong 2 giây, mỗi lượt không quá 17 bước | Chưa kiểm chứng trực tiếp trên máy |

## 6. Độ phức tạp

- Kiểm tra tăng ngặt `is_strictly_sorted(codes)`: `O(n)`.
- Tìm kiếm nhị phân `find_code` chạy `q` lần: `O(q * log2(n))`.
- Tổng độ phức tạp thời gian của `lookup_report`: `O(n + q * log2(n))`.
- Độ phức tạp không gian: `O(q)` cho danh sách dòng báo cáo.
- Ước lượng khi `n = 100.000` và `q = 10.000` (suy ra từ công thức):
  - **Nhị phân:** Tối đa 17 bước/lượt, tổng tối đa khoảng `170.000` bước.
  - **Tuần tự:** Trung bình `50.000` bước/lượt (tổng khoảng `500.000.000` bước), xấu nhất `100.000` bước/lượt (tổng `1.000.000.000` bước).
  - Nhị phân ít hơn tuần tự khoảng hàng nghìn lần.
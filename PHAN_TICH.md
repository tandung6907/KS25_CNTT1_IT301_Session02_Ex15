# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `(["A", "A"], 2)` | `["A"]` | `[]` | Sai | `["A"] / ["A"]` |
| 2 | `(["a", "A", "a"], 1)` | `["A"]` | `["a"]` | Sai | `["A"] / ["A"]` |
| 3 | `(["KH09", "KH02", "KH09", "KH02"], 1)` | `["KH02", "KH09"]` | `["KH09", "KH02"]` | Sai | `["KH02", "KH09"] / ["KH02", "KH09"]` |
| 4 | `(["A", "B"], 2)` | `[]` | `[]` | Đúng | `[] / []` |
| 5 | `(["KH03 ", "KH03", "KH03 "], 1)` | `["KH03"]` | `["KH03 "]` | Sai | `["KH03"] / ["KH03"]` |
| 6 | `([" kh01", "KH01", "KH01"], 2)` | `["KH01"]` | `[]` | Sai | `["KH01"] / ["KH01"]` |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| Sai ngưỡng | Bộ 1 | `buyers.count(b) > min_orders` | Dùng `>` nên khách có đúng số đơn yêu cầu bị loại; phải dùng `>=`. |
| Không chuẩn hóa mã | Bộ 2 | `buyers.count(b)` và `result.append(b)` | Đếm và trả mã gốc, nên chữ hoa/thường hoặc khoảng trắng tạo thành các mã khác nhau. |
| Không sắp xếp kết quả | Bộ 3 | `return result` | Kết quả theo thứ tự gặp khách lần đầu, không phải thứ tự tăng dần theo mã. |

### Chạy tay lỗi 1

Dữ liệu `["A", "A"]`, ngưỡng `2`:

| Lượt | Mã đang xét | `count` | Điều kiện cũ `count > 2` | Kết quả cũ |
|---|---|---:|---|---|
| 1 | `A` | 2 | Sai | `[]` |

Khách có đúng 2 đơn nên kết quả đúng là `["A"]`; điều kiện phải là `count >= 2`.

### Chạy tay lỗi 2

Dữ liệu `["a", "A", "a"]`, ngưỡng `1`:

| Lượt | Mã đang xét | `buyers.count(mã)` | Kết quả cũ |
|---|---|---:|---|
| 1 | `a` | 2 | `["a"]` |
| 2 | `A` | 1 | `["a"]` |
| 3 | `a` | 2 | `["a"]` |

Sau khi chuẩn hóa, cả ba mã là `A`, nên kết quả đúng là `["A"]`.

### Chạy tay lỗi 3

Dữ liệu `["KH09", "KH02", "KH09", "KH02"]`, ngưỡng `1`:

| Lượt | Mã đang xét | Số lần xuất hiện | Kết quả cũ |
|---|---|---:|---|
| 1 | `KH09` | 2 | `["KH09"]` |
| 2 | `KH02` | 2 | `["KH09", "KH02"]` |
| 3, 4 | Đã có trong kết quả | 2 | `["KH09", "KH02"]` |

Hàm không sắp xếp trước khi trả về; kết quả đúng phải là `["KH02", "KH09"]`.

## 3. Độ phức tạp thật của mã AI

Với `n` đơn có `n` khách khác nhau, `count()` chạy `n` lần và mỗi lần duyệt `n` phần tử: **n² lần so sánh**. Nếu cả `n` khách đều đủ ngưỡng, `in result` thực hiện tối đa `0 + 1 + ... + (n - 1) = n(n - 1)/2` lần so sánh.

Big-O thời gian: **O(n²)**; bộ nhớ phụ: **O(n)** trong trường hợp xấu nhất vì `result` có thể chứa `n` mã. Bản đã sửa dùng thêm list chuẩn hóa nên vẫn là O(n) bộ nhớ.

Với 50.000 đơn của 25.000 khách (mỗi khách có 2 đơn), đo được:

- Mã dùng `count()`: **28,435 giây**.
- Giải pháp sắp xếp và gom nhóm: **0,009 giây**.
- Môi trường đo: Python 3.14.6, Windows 64-bit, AMD64.

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Giữ cách duyệt | Vẫn cần xét từng mã; biến đầu vào được chuẩn hóa trước. |
| `buyers.count(b) > min_orders` | Sửa | Đếm trên danh sách chuẩn hóa và dùng `>=` để tính cả trường hợp đúng ngưỡng. |
| `b not in result` và `append` | Giữ | Ngăn thêm trùng mã; sau đó sắp xếp kết quả. |
| Giá trị trả về `result` | Sửa | Trả `sorted(result)` để đúng thứ tự mã tăng dần. |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | `count()` và tìm trong list tạo thời gian O(n²); kết quả dùng O(n) bộ nhớ. |

## 5. Giải pháp thứ hai

Ý tưởng: chuẩn hóa các mã, sắp xếp chúng rồi đếm các mã giống nhau đứng liền nhau.

Mã giả:

```text
chuẩn hóa và sắp xếp buyers thành danh sách
duyệt từng nhóm mã giống nhau liên tiếp:
    nếu số phần tử trong nhóm >= min_orders: thêm mã vào kết quả
trả về kết quả
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | 28,435 giây | 0,009 giây |
| Dễ đọc | Ngắn, dễ hiểu nhưng chậm | Dễ theo dõi; cần bước gom nhóm sau sắp xếp |
| Phù hợp với 100 đơn / 50.000 đơn | Dùng được với 100 đơn; chậm với 50.000 đơn | Dùng được cho cả hai, phù hợp hơn với 50.000 đơn |

Giải pháp chọn cho báo cáo quý và lý do: **`loyal_customers_fast`**, vì kết quả đúng và xử lý 50.000 đơn nhanh hơn rõ rệt.

# PHÂN TÍCH IT301 – SESSION01 – EX02

## 1. Phân tích hàm total_revenue

### 1.1. Các dòng lệnh được thực hiện

Theo quy ước, mỗi dòng lệnh được thực hiện là một bước.

Với n đơn hàng:

| Dòng lệnh | Số lần thực hiện | Số bước |
|---|---:|---:|
| `total = 0` | 1 | 1 |
| `total += order["amount"]` | n | n |
| `return total, steps` | 1 | 1 |
| **Tổng** | | **n + 2** |

Do đó, hàm có số bước:

f(n) = n + 2.

### 1.2. Lỗi trong mã cũ

Mã cũ đặt:

```python
steps += 1
```

ở ngoài vòng lặp.

Vì vậy, dòng này chỉ chạy một lần, dù danh sách có 10 hay 1.000 đơn hàng.

Nó không đếm được số lần thực hiện dòng:

```python
total += order["amount"]
```

Cách sửa là đặt lệnh tăng `steps` ngay sau dòng cộng doanh thu bên trong vòng lặp.

Ngoài ra, cần đếm hai dòng khởi tạo và `return`, nên số bước đầy đủ là n + 2.

## 2. Phân tích hàm count_big_orders

### 2.1. Số lần thực hiện từng dòng

Gọi:
- n là tổng số đơn hàng.
- k là số đơn có giá trị từ ngưỡng trở lên.

Theo quy ước:

| Dòng lệnh | Số lần thực hiện | Số bước |
|---|---:|---:|
| `count = 0` | 1 | 1 |
| `if order["amount"] >= threshold` | n | n |
| `count += 1` | k | k |
| `return count, steps` | 1 | 1 |
| **Tổng** | | **n + k + 2** |

Do đó:

f(n, k) = n + k + 2.

Lệnh `if` luôn được thực hiện với mỗi đơn hàng, dù điều kiện đúng hay sai. Lệnh `count += 1` chỉ được thực hiện khi đơn hàng đạt ngưỡng.

### 2.2. Số bước nhỏ nhất và lớn nhất với 1.000 đơn

**Trường hợp nhỏ nhất:**

Không có đơn nào đạt ngưỡng, k = 0.

f(1000, 0) = 1000 + 0 + 2 = 1002 bước.

Trường hợp này xảy ra khi tất cả đơn đều có giá trị nhỏ hơn 500.000đ.

**Trường hợp lớn nhất:**

Tất cả 1.000 đơn đều đạt ngưỡng, k = 1000.

f(1000, 1000) = 1000 + 1000 + 2 = 2002 bước.

Trường hợp này xảy ra khi tất cả đơn đều có giá trị từ 500.000đ trở lên.

## 3. Lỗi điều kiện đơn lớn

Mã cũ sử dụng:

```python
if order["amount"] > threshold:
```

Điều kiện này chỉ đếm đơn có giá trị lớn hơn 500.000đ, bỏ sót đơn có giá trị đúng 500.000đ.

Theo quy tắc nghiệp vụ, đơn lớn là đơn có giá trị từ 500.000đ trở lên.

Điều kiện đúng là:

```python
if order["amount"] >= threshold:
```

Với 5 đơn mẫu:

- DH2001: 120.000đ – không tính.
- DH2002: 560.000đ – tính.
- DH2003: 500.000đ – tính.
- DH2004: 89.000đ – không tính.
- DH2005: 1.250.000đ – tính.

Kết quả có 3 đơn lớn.

## 4. Phân tích Big-O

Mã cũ ghi:

```python
"O(n + 2)"
"O(2n + 2)"
```

Theo quy tắc Big-O, bỏ hệ số và các số hạng không phụ thuộc n.

Do đó:

- O(n + 2) rút gọn thành O(n).
- O(2n + 2) rút gọn thành O(n).

Hai hàm có số bước khác nhau nhưng cùng Big-O vì cả hai đều tăng tuyến tính theo số lượng đơn hàng.

`total_revenue` có số bước n + 2.

`count_big_orders` có số bước n + k + 2. Vì k không vượt quá n nên số bước lớn nhất là 2n + 2.

Cả hai đều có độ phức tạp thời gian O(n).

## 5. Khi số đơn tăng từ 1.000 lên 10.000

Với `total_revenue`:

- 1.000 đơn: 1.000 + 2 = 1.002 bước.
- 10.000 đơn: 10.000 + 2 = 10.002 bước.

Tỷ lệ:

10.002 / 1.002 ≈ 9,98 lần.

Như vậy, khi số đơn tăng 10 lần, số bước tăng xấp xỉ 10 lần, phù hợp với độ phức tạp O(n).

## 6. Kết luận

Mã cũ có ba lỗi:

1. Đặt `steps += 1` ngoài vòng lặp trong `total_revenue`, khiến không đếm được từng lượt cộng doanh thu.
2. Trong `count_big_orders`, chỉ tăng số bước khi điều kiện đúng, bỏ sót các lượt kiểm tra điều kiện sai.
3. Sử dụng `>` nên bỏ sót đơn có giá trị đúng bằng ngưỡng 500.000đ.

Sau khi sửa:

- `total_revenue` có số bước n + 2.
- `count_big_orders` có số bước n + k + 2.
- Big-O của cả hai hàm là O(n).

Cách đếm mới phản ánh đúng số dòng lệnh được thực hiện và giúp nhóm hạ tầng ước lượng thời gian chạy báo cáo chính xác hơn.
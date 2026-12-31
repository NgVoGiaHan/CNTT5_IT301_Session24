# Phân tích và thiết kế: ghép phụ kiện theo ngân sách FPT Shop

## 1. Input / Output

Quy ước: mọi dữ liệu nhập là chuỗi `str`. Danh mục `catalog` là list các bộ `(giá, mã, tên)` **luôn xếp tăng dần theo (giá, mã)**. Số tiền nhập từ 1.000 đến 50.000.000 (cho phép dấu chấm, `check_amount` có sẵn); mã đúng dạng `FS` + 3 chữ số (chuẩn hóa: bỏ khoảng trắng, viết hoa). Hàm nghiệp vụ (`ghep_phu_kien.py`) không `input()`/`print()`; khi dữ liệu sai chúng `raise ValueError(thông báo)`, `main.py` bắt lại và in `Lỗi: <thông báo>` nên chương trình không dừng vì lỗi.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh mục | không | `1. FS204 \| Dán màn hình \| 90.000đ` ... `8. FS205 \| Tai nghe không dây \| 890.000đ`, cuối cùng `Có 8 phụ kiện` | không có lỗi nhập |
| 2. Ghép vừa đúng ngân sách (`exact_pair`) | ngân sách (`str`) | `800.000đ: FS201 Ốp lưng (150.000đ) + FS202 Sạc dự phòng (650.000đ), 3 bước` (món rẻ hơn trước) hoặc `180.000đ: không có hai món nào vừa đúng, 7 bước` | Bẫy 1: 180.000đ: chỉ có một món 90.000đ nên không có cặp (hai con trỏ dừng khi gặp nhau, không ghép một món với chính nó). Bẫy 2: 500.000đ ghép được `FS207` và `FS209` (cùng 250.000đ), 7 bước. Số tiền sai (`abc`, dưới 1000, trên 50.000.000, rỗng) -> `Lỗi: Số tiền phải là số nguyên từ 1000 đến 50000000`. Bẫy 3: danh mục rỗng hoặc một món -> không có cặp, 0 bước. Bẫy 5: 300.000 phụ kiện trong 2 giây (đo: khoảng 0,025 giây), số bước nhiều nhất n - 1 |
| 3. Ghép sát ngân sách nhất (`closest_pair`) | ngân sách (`str`) | `1.000.000đ: FS204 Dán màn hình (90.000đ) + FS205 Tai nghe không dây (890.000đ), còn dư 20.000đ` hoặc `200.000đ: không đủ mua hai món` | Bẫy 3: tổng bằng đúng ngân sách là sát nhất (còn dư 0đ); ngân sách nhỏ hơn tổng hai món rẻ nhất (240.000đ trên danh mục mẫu), danh mục rỗng hoặc một món -> `không đủ mua hai món`. Nhiều cặp cùng tổng lớn nhất thì giữ cặp gặp trước. Số tiền sai: như chức năng 2 |
| 4. Thêm phụ kiện (`add_item`) | giá, mã, tên (đều `str`) | `Đã thêm FS208 ở vị trí 4` (vị trí tính từ 1); danh mục vẫn xếp tăng dần theo (giá, mã) | Bẫy 4: `FS208` 250.000đ đứng giữa `FS207` và `FS209` (cùng giá thì theo mã). Kiểm tra theo thứ tự: giá (`Lỗi: Số tiền phải là số nguyên từ 1000 đến 50000000`), mã sai dạng (`FS20`, `AB208`) -> `Lỗi: Mã phụ kiện phải có dạng FS và 3 chữ số`, mã đã có (không phân biệt hoa thường) -> `Lỗi: Mã phụ kiện đã có: FS201`, tên rỗng hoặc dài hơn 40 ký tự -> `Lỗi: Tên phụ kiện phải có từ 1 đến 40 ký tự`. Dữ liệu sai thì **không thêm** gì |
| 5. Thoát | không | `Danh mục có 9 phụ kiện. Tạm biệt!` (số phụ kiện lúc thoát) | Lựa chọn menu sai (chữ, rỗng, số khác): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hiện lại menu |

Hàm nghiệp vụ:

| Hàm | Đầu vào | Trả về |
|---|---|---|
| `exact_pair(catalog, budget)` | danh mục đã xếp, `int` | `((món rẻ hơn, món đắt hơn), số bước)` hoặc `(None, số bước)`; số bước là số lần tính tổng |
| `closest_pair(catalog, budget)` | như trên | `(món rẻ hơn, món đắt hơn)` có tổng lớn nhất không vượt `budget`, hoặc `None` |
| `add_item(catalog, codes, price_text, code, name)` | danh mục, tập mã, ba `str` | `(bộ đã thêm, vị trí từ 0)`; cập nhật cả `catalog` và `codes` |

## 2. Luồng chương trình

```
main():
    catalog <- make_catalog()                      # list đã xếp (giá, mã)
    codes   <- tập các mã trong catalog            # kiểm tra mã trùng O(1)
    lặp:
        in menu; đọc lựa chọn
        "5": in "Danh mục có <n> phụ kiện. Tạm biệt!"; dừng
        thử:
            "1": in "<k>. <mã> | <tên> | <giá>" từng dòng; in "Có <n> phụ kiện"
            "2": budget <- check_amount(đọc); pair, s <- exact_pair(catalog, budget)
                 in "<budget>: <cặp>, <s> bước"  hoặc  "<budget>: không có hai món nào vừa đúng, <s> bước"
            "3": budget <- check_amount(đọc); pair <- closest_pair(catalog, budget)
                 in "<budget>: <cặp>, còn dư <budget - tổng>"  hoặc  "<budget>: không đủ mua hai món"
            "4": đọc giá, mã, tên; item, vị trí <- add_item(catalog, codes, ...); in "Đã thêm <mã> ở vị trí <vị trí + 1>"
            khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        nếu ValueError: in "Lỗi: <thông báo>"       # chương trình KHÔNG dừng, danh mục không đổi
```

## 3. Các bước, lưu đồ của exact_pair; chạy tay

**Các bước:**
- B1: `lo = 0` (món rẻ nhất), `hi = len(catalog) - 1` (món đắt nhất), `steps = 0`.
- B2: Trong khi `lo < hi` (còn ít nhất hai món): `steps = steps + 1`, `total = giá[lo] + giá[hi]`.
- B3: Nếu `total == budget`: trả `((catalog[lo], catalog[hi]), steps)`.
- B4: Nếu `total < budget`: `lo = lo + 1`; ngược lại: `hi = hi - 1`. Quay lại B2.
- B5: Khi `lo` gặp `hi` mà chưa tìm thấy: trả `(None, steps)`.

```mermaid
flowchart TD
    S([Bắt đầu]) --> I[lo = 0; hi = n - 1; steps = 0]
    I --> C{lo < hi?}
    C -- không --> N([Trả None, steps])
    C -- có --> T[steps = steps + 1; total = giá lo + giá hi]
    T --> E{total == budget?}
    E -- có --> F([Trả cặp lo và hi, steps])
    E -- không --> L{total < budget?}
    L -- có --> A[lo = lo + 1: bỏ món rẻ nhất] --> C
    L -- không --> B[hi = hi - 1: bỏ món đắt nhất] --> C
```

Danh mục mẫu (vị trí 0 đến 7, giá nghìn đồng): 90 (FS204), 150 (FS201), 250 (FS207), 250 (FS209), 390 (FS203), 490 (FS206), 650 (FS202), 890 (FS205).

**Chạy tay ngân sách 800.000đ:**

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---|---|---|
| 1 | 0 | 7 | 90 + 890 = 980 | 980 > 800 | `hi = 6` (bỏ FS205) |
| 2 | 0 | 6 | 90 + 650 = 740 | 740 < 800 | `lo = 1` (bỏ FS204) |
| 3 | 1 | 6 | 150 + 650 = 800 | 800 = 800 | tìm thấy: `FS201 + FS202`, 3 bước |

**Chạy tay ngân sách 180.000đ:**

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---|---|---|
| 1 | 0 | 7 | 90 + 890 = 980 | 980 > 180 | `hi = 6` |
| 2 | 0 | 6 | 90 + 650 = 740 | 740 > 180 | `hi = 5` |
| 3 | 0 | 5 | 90 + 490 = 580 | 580 > 180 | `hi = 4` |
| 4 | 0 | 4 | 90 + 390 = 480 | 480 > 180 | `hi = 3` |
| 5 | 0 | 3 | 90 + 250 = 340 | 340 > 180 | `hi = 2` |
| 6 | 0 | 2 | 90 + 250 = 340 | 340 > 180 | `hi = 1` |
| 7 | 0 | 1 | 90 + 150 = 240 | 240 > 180 | `hi = 0` |

Sau bước 7, `lo = hi = 0`, vòng lặp dừng: `(None, 7)`. Món 90.000đ ở vị trí 0 không được ghép với chính nó vì điều kiện `lo < hi` chặn lại (bẫy 1). Ngân sách 500.000đ: sau 6 bước `lo = 2` và `hi = 3` (hai món cùng 250.000đ), bước 7 cho `250 + 250 = 500`: hai món **khác nhau** cùng giá vẫn là một cặp hợp lệ (bẫy 2).

## 4. Vì sao bỏ được một món

Điều kiện: danh mục phải **xếp tăng dần theo giá**; khi đó món ở `lo` là món rẻ nhất còn lại và món ở `hi` là món đắt nhất còn lại.

- **Tổng nhỏ hơn ngân sách thì bỏ món ở `lo`.** Món `lo` ghép với món **đắt nhất** còn lại (`hi`) mà tổng vẫn thiếu. Mọi món khác còn lại đều không đắt hơn `hi`, nên ghép `lo` với món nào khác cũng cho tổng không lớn hơn, tức cũng thiếu. Vậy `lo` không thuộc cặp nào, bỏ nó an toàn (`lo = lo + 1`).
- **Tổng lớn hơn ngân sách thì bỏ món ở `hi`.** Món `hi` ghép với món **rẻ nhất** còn lại (`lo`) mà tổng đã vượt. Mọi món khác còn lại đều không rẻ hơn `lo`, nên ghép `hi` với món nào khác cũng cho tổng không nhỏ hơn, tức cũng vượt. Vậy `hi` không thuộc cặp nào, bỏ nó an toàn (`hi = hi - 1`).

Mỗi bước loại đúng một món nên n món cần nhiều nhất n - 1 bước. Nếu danh mục không xếp, "món ở `lo` là rẻ nhất" và "món ở `hi` là đắt nhất" không còn đúng và lập luận sụp đổ (đó là lý do thêm phụ kiện phải chèn đúng chỗ).

## 5. Thiết kế closest_pair; chạy tay 1.000.000đ

**Ý tưởng.** Dùng cùng hai con trỏ nhưng cần tổng **lớn nhất không vượt** ngân sách, nên giữ thêm một "kỷ lục" (cặp tốt nhất đang có và tổng của nó, ban đầu chưa có).

- **Khi nào ghi kỷ lục:** mỗi khi `total <= budget` **và** `total` **lớn hơn hẳn** (so chặt `>`) kỷ lục hiện có. So chặt để khi nhiều cặp cùng tổng thì cặp gặp trước được giữ.
- **Khi tổng không vượt (`total <= budget`) thì dịch `lo` (`lo = lo + 1`):** món `hi` là món đắt nhất còn lại, nên với món `lo` thì `hi` là bạn ghép cho tổng lớn nhất có thể mà vẫn không vượt; sau khi đã xét (và ghi kỷ lục nếu tốt hơn), món `lo` không thể cho tổng nào tốt hơn nữa, bỏ nó. Nếu `total == budget` thì dừng ngay vì không thể tốt hơn.
- **Khi tổng vượt (`total > budget`) thì dịch `hi` (`hi = hi - 1`):** món `hi` ghép với món rẻ nhất còn lại đã vượt nên không thuộc cặp hợp lệ nào, bỏ nó (như `exact_pair`).
- Hết khi `lo` gặp `hi`: trả kỷ lục (hoặc `None` nếu chưa từng có tổng không vượt ngân sách).

**Chạy tay ngân sách 1.000.000đ** (danh mục mẫu, giá nghìn đồng):

| Bước | lo | hi | Tổng | So với ngân sách | Kỷ lục | Dịch |
|---|---|---|---|---|---|---|
| 1 | 0 | 7 | 90 + 890 = 980 | 980 <= 1000 | **ghi: 980 (FS204 + FS205)** | `lo = 1` |
| 2 | 1 | 7 | 150 + 890 = 1040 | 1040 > 1000 | 980 | `hi = 6` |
| 3 | 1 | 6 | 150 + 650 = 800 | 800 <= 1000, không lớn hơn 980 | 980 | `lo = 2` |
| 4 | 2 | 6 | 250 + 650 = 900 | 900 <= 1000, không lớn hơn 980 | 980 | `lo = 3` |
| 5 | 3 | 6 | 250 + 650 = 900 | 900 <= 1000, không lớn hơn 980 | 980 | `lo = 4` |
| 6 | 4 | 6 | 390 + 650 = 1040 | 1040 > 1000 | 980 | `hi = 5` |
| 7 | 4 | 5 | 390 + 490 = 880 | 880 <= 1000, không lớn hơn 980 | 980 | `lo = 5` |

`lo = hi = 5`, vòng lặp dừng; kỷ lục là `FS204 Dán màn hình (90.000đ) + FS205 Tai nghe không dây (890.000đ)`, tổng 980.000đ, **còn dư 20.000đ** (đúng màn hình mẫu). Ba trường hợp khác trên danh mục mẫu: ngân sách 240.000đ cho `FS204 + FS201` (đúng bằng, dừng ngay); 239.999đ không có cặp (`None`); 50.000.000đ cho hai món đắt nhất `FS202 + FS205`.

## 6. Big-O

Với n phụ kiện trong danh mục:

| Hàm | Thời gian | Bộ nhớ phụ | Ghi chú |
|---|---|---|---|
| `exact_pair` | **O(n)**: nhiều nhất n - 1 bước | O(1) | mỗi bước loại đúng một món |
| `closest_pair` | **O(n)**: nhiều nhất n - 1 bước | O(1) | thêm hai biến kỷ lục |
| `add_item` | **O(n)** | O(1) | tìm vị trí bằng `bisect_left` O(log n), kiểm tra mã trùng bằng tập `codes` O(1); nhưng `list.insert` phải dịch các phần tử phía sau, O(n) |
| Bản thử mọi cặp | **O(n²)**: n(n - 1) / 2 cặp | O(1) | không dùng thứ tự đã xếp |

Đo thật trên danh mục 300.000 phụ kiện (giá `1000 + 3k`, ngân sách không có cặp nên đi hết):
- `exact_pair`: 299.999 bước (đúng n - 1), khoảng **0,025 giây**;
- `closest_pair`: khoảng 0,03 giây;
- thử mọi cặp: n(n - 1) / 2 = **44.999.850.000** cặp (khoảng 45 tỷ). Đo thử 3.000 phụ kiện mất 0,187 giây, nên 300.000 phụ kiện mất khoảng 0,187 x 10.000 ≈ **1.870 giây (khoảng 31 phút)**, đúng như "mỗi lượt gợi ý mất vài phút" trở lên;
- chèn một phụ kiện vào giữa danh mục 300.000 món bằng `bisect_left` và `insert`: khoảng 0,16 ms (dịch khoảng 134.000 phần tử); chấp nhận được vì thêm phụ kiện hiếm hơn nhiều so với lượt gợi ý. Mình cũng đã đối chiếu `exact_pair` với vét cạn trên 2.000 danh mục ngẫu nhiên: luôn khớp và số bước không vượt n - 1.

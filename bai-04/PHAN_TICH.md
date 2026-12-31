# Phân tích và thiết kế: nhập lô mã đơn Ahamove

## 1. Input / Output

Quy ước: mọi dữ liệu nhập là chuỗi `str`. Mã đúng có dạng `AH` + 6 chữ số; `normalize` bỏ khoảng trắng hai đầu, viết hoa, sai dạng thì báo `Mã đơn không hợp lệ: <chuỗi đã nhập>`. Vị trí tính **từ 1**. Hàm nghiệp vụ (`nhap_lo.py`) không `input()`/`print()`; khi dữ liệu sai chúng `raise ValueError(thông báo)`, `main.py` bắt lại và in `Lỗi: <thông báo>` nên chương trình không dừng vì lỗi.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các mã đã nhập | không | `1. AH000101` ... `5. AH000112`, cuối cùng `Có 5 mã` | không có lỗi nhập |
| 2. Kiểm tra lô (`parse_batch`, `first_duplicate`) | các mã cách nhau bởi dấu phẩy (`str`); **không** nhập vào hệ thống | `Lô 2 mã: không có mã lặp` hoặc `Lô 3 mã: mã thứ 3 lặp lại mã thứ 1 (AH000201)` | Bẫy 1: `ah000201` và `AH000201 ` là một mã (chuẩn hóa trước khi so). Bẫy 2: lô `201, 202, 203, 202, 201` báo `mã thứ 4 lặp lại mã thứ 2`, không phải mã thứ 5 lặp mã thứ 1; mã lặp ba lần vẫn báo lần lặp thứ nhất. Bẫy 4: lô rỗng (`","`, `" , "`) -> `Lỗi: Lô không có mã nào`; có một mã sai dạng -> `Lỗi: Mã đơn không hợp lệ: AH12`. Phần rỗng giữa hai dấu phẩy (`a,,b`) bị bỏ qua, không tính vào số mã của lô |
| 3. Nhập lô (`import_batch`) | các mã cách nhau bởi dấu phẩy (`str`) | `Đã nhập 2 mã, bỏ 2 mã trùng`, nếu có mã bị bỏ thì thêm dòng `Mã bị bỏ: AH000105, AH000201` (theo thứ tự gặp) | Bẫy 3: mã lặp trong chính lô chỉ được thêm **một** lần (lần thứ hai bị bỏ); mã đã có từ trước bị bỏ. Bẫy 4: lô rỗng hoặc có một mã sai dạng -> chỉ báo lỗi và **không nhập mã nào** của lô (`parse_batch` kiểm tra cả lô trước khi nhập). Lô toàn mã trùng: `Đã nhập 0 mã, bỏ 1 mã trùng` |
| 4. Tra một mã (`position_of`) | một mã (`str`) | `Mã AH000202 ở vị trí 7` hoặc `Chưa có mã AH000999` | Bẫy 1: `ah000202` được chuẩn hóa. Sai dạng (`202`) -> `Lỗi: Mã đơn không hợp lệ: 202`. Bẫy 5: tra bằng từ điển, không duyệt list |
| 5. Thoát | không | `Hệ thống có 7 mã. Tạm biệt!` (số mã lúc thoát) | Lựa chọn menu sai (chữ, rỗng, số khác): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hiện lại menu |

Hàm nghiệp vụ:

| Hàm | Đầu vào | Trả về |
|---|---|---|
| `parse_batch(text)` | `str` | list mã đã chuẩn hóa, giữ thứ tự và mã lặp; lô rỗng -> `ValueError("Lô không có mã nào")` |
| `first_duplicate(codes)` | list mã | `(vị trí lần đầu, vị trí lặp)` (từ 1) của lần lặp **đầu tiên gặp**, hoặc `None`; không sửa `codes` |
| `import_batch(stock, known, codes)` | list `stock`, tập `known`, list mã | `(số mã đã thêm, list mã bị bỏ theo thứ tự gặp)`; thêm vào cuối `stock` và vào `known` |
| `position_of(positions, text)` | từ điển mã -> số thứ tự; `str` | số thứ tự (từ 1) hoặc `None`; sai dạng -> `ValueError` |

## 2. Luồng chương trình

```
main():
    stock     <- make_stock()                                     # list theo thứ tự nhập
    known     <- tập các mã trong stock                           # trả lời "đã có chưa?"
    positions <- từ điển {mã: số thứ tự từ 1} của stock           # trả lời "ở vị trí nào?"
    lặp:
        in menu; đọc lựa chọn
        "5": in "Hệ thống có <len(stock)> mã. Tạm biệt!"; dừng
        thử:
            "1": in "<k>. <mã>" cho từng mã của stock; in "Có <n> mã"
            "2": codes <- parse_batch(đọc lô); r <- first_duplicate(codes)
                 in "Lô <n> mã: không có mã lặp"  hoặc  "Lô <n> mã: mã thứ <j> lặp lại mã thứ <i> (<mã>)"
            "3": codes <- parse_batch(đọc lô)          # lô sai thì lỗi tại đây, chưa nhập gì
                 before <- len(stock); added, skipped <- import_batch(stock, known, codes)
                 với mỗi mã mới (vị trí từ before đến hết stock): positions[mã] <- vị trí + 1
                 in "Đã nhập <a> mã, bỏ <b> mã trùng"; nếu có mã bị bỏ: in "Mã bị bỏ: <các mã>"
            "4": i <- position_of(positions, đọc mã); in "Mã <mã> ở vị trí <i>" hoặc "Chưa có mã <mã>"
            khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        nếu ValueError: in "Lỗi: <thông báo>"       # chương trình KHÔNG dừng
```

## 3. Các bước, lưu đồ của first_duplicate; chạy tay

**Các bước:**
- B1: Tạo từ điển rỗng `first_seen` (mã -> vị trí lần đầu thấy).
- B2: Lấy lần lượt từng mã của `codes`, vị trí đếm từ 1.
- B3: **Tra trước**: nếu mã đã có trong `first_seen`: đây là lần lặp đầu tiên, trả `(first_seen[mã], vị trí hiện tại)` và dừng.
- B4: **Ghi sau**: chưa có thì ghi `first_seen[mã] = vị trí hiện tại`, sang mã kế tiếp.
- B5: Hết lô mà không gặp lặp: trả `None`.

```mermaid
flowchart TD
    S([Bắt đầu]) --> I[first_seen = từ điển rỗng; vị trí = 1]
    I --> N{Còn mã?}
    N -- không --> R([Trả None])
    N -- có --> T{Mã đã có trong first_seen?}
    T -- có --> F([Trả: vị trí lần đầu, vị trí hiện tại])
    T -- không --> W[Ghi first_seen mã = vị trí hiện tại; vị trí = vị trí + 1] --> N
```

**Chạy tay lô `AH000201, AH000202, AH000203, AH000202, AH000201`:**

| Mã thứ | Mã | Đã gặp chưa? | Từ điển sau bước |
|---|---|---|---|
| 1 | AH000201 | chưa | `{AH000201: 1}` |
| 2 | AH000202 | chưa | `{AH000201: 1, AH000202: 2}` |
| 3 | AH000203 | chưa | `{AH000201: 1, AH000202: 2, AH000203: 3}` |
| 4 | AH000202 | **rồi** (ở vị trí 2) | dừng, trả `(2, 4)`: "mã thứ 4 lặp lại mã thứ 2" |

Hàm dừng ở mã thứ 4, nên không bao giờ xét mã thứ 5 (`AH000201` lặp mã thứ 1): đúng bẫy 2. Với lô `201, 202, 201, 201` hàm cũng trả `(1, 3)` (lần lặp thứ nhất, không phải mã thứ 4).

## 4. Ba cấu trúc dữ liệu song song

Chương trình giữ **cùng lúc** ba cấu trúc cho cùng một tập mã; mỗi cấu trúc trả lời một loại câu hỏi:

| Cấu trúc | Kiểu | Trả lời câu hỏi nào | Chi phí |
|---|---|---|---|
| `stock` | list | **Thứ tự**: mã thứ k là gì, in theo thứ tự nhập, có bao nhiêu mã (`len`) | in O(n); truy cập theo vị trí O(1); **tra "có mã X không" O(n)** (phải duyệt) |
| `known` | tập (set) | **Đã có chưa**: mã X đã nhập chưa (dùng khi nhập lô để bỏ mã trùng) | O(1) trung bình |
| `positions` | từ điển mã -> số thứ tự | **Ở vị trí nào**: mã X là mã thứ mấy (dùng khi tra một mã) | O(1) trung bình |

Mỗi cấu trúc làm tốt đúng một việc: list giữ thứ tự nhưng tra chậm; set tra "có hay không" nhanh nhưng không biết vị trí và không có thứ tự; từ điển cho vị trí trong O(1). (Về mặt chức năng, `positions` cũng trả lời được "đã có chưa", nên `known` là thừa nếu chỉ cần tính đúng; nhóm giữ cả hai theo thiết kế của đề, đổi lại tốn thêm bộ nhớ: với 200.000 mã đo được list khoảng 1,5 MB, set khoảng 8 MB, từ điển khoảng 7,3 MB.)

**Phải cập nhật khi nào:** cả ba chỉ đổi khi có mã mới được nhập (chức năng 3). Mỗi mã mới (mã chưa có): `stock.append(mã)`, `known.add(mã)` (trong `import_batch`) và `positions[mã] = len(stock)` (trong `main`, vì `import_batch` không nhận `positions`; sau lần nhập, `main` duyệt các phần tử mới thêm ở cuối `stock` để ghi số thứ tự của chúng). Mã bị bỏ thì không đổi gì. Chương trình hiện chưa có chức năng xóa; nếu thêm thì phải cập nhật **cả ba** và xóa ở giữa list làm các số thứ tự phía sau lùi một, tức phải cập nhật lại cả những mã phía sau trong `positions` (O(n)). Quên cập nhật một cấu trúc làm chúng lệch nhau (ví dụ mã nằm trong `stock` nhưng `known` không có thì nhập lại sẽ bị trùng; `positions` thiếu thì tra báo "chưa có" dù mã đã nhập).

## 5. Số phép so và Big-O

**Số phép so của bản cũ với lô 200.000 mã không lặp.** Bản cũ so từng mã với mọi mã đứng trước nó: mã thứ j (từ 0) so với j mã trước, mã không lặp nên so đủ j lần. Tổng: 0 + 1 + ... + 199.999 = 200.000 x 199.999 / 2 = **19.999.900.000** (khoảng **20 tỷ** phép so, cỡ n²/2). Đo thật với cách cũ viết bằng list (`c in seen`, `seen.append(c)`) trên máy này:

| n mã không lặp | Số phép so | Cách cũ (list) | Cách mới (`first_duplicate`) |
|---|---|---|---|
| 5.000 | 12.497.500 | 0,095 giây | 0,0006 giây |
| 10.000 | 49.995.000 | 0,381 giây | 0,0010 giây |
| 20.000 | 199.990.000 | 1,538 giây (gấp 4 lần khi n gấp đôi) | 0,0020 giây |
| 200.000 | 19.999.900.000 | khoảng **154 giây** (ước lượng: 1,538 giây x 100, vì n gấp 10 thì n² gấp 100; vượt xa giới hạn 2 giây) | **0,041 giây** |

Các số đo khác của cách mới: nhập 250.000 mã (200.000 mã mới và 50.000 mã lặp) mất khoảng 0,03 giây; 100.000 lần tra vị trí bằng từ điển mất khoảng 0,025 giây, trong khi một lần tìm bằng `list.index` trên 200.000 mã mất khoảng 1,7 ms.

**Big-O** (n là số mã trong lô, s là số mã đang có trong hệ thống):

| Thao tác | Cách cũ (tra trong list) | Cách mới (từ điển, tập) |
|---|---|---|
| Kiểm tra lô (`first_duplicate`) | **O(n²)**: mỗi mã so với mọi mã trước | **O(n)**: một lượt, mỗi lần tra và ghi O(1) trung bình |
| Nhập lô (`import_batch`) | **O(n·(s + n))**: mỗi mã phải tra trong `stock` (dài s đến s + n) | **O(n)**: mỗi mã tra `known` O(1), không phụ thuộc s |
| Tra một mã (`position_of`) | **O(s)**: duyệt list (`index`) | **O(1)** trung bình: `positions.get` |
| Bộ nhớ phụ | O(1) cho kiểm tra lô | **O(n)** cho từ điển `first_seen`; thêm O(s) cho `known` và `positions` (đánh đổi bộ nhớ lấy thời gian) |

Vì sao bản mới nhanh: bảng băm biến câu hỏi "mã này đã gặp chưa" từ phép duyệt O(n) thành một lần tra O(1), nên cả lô chỉ cần một lượt duyệt O(n) thay vì n lượt duyệt lồng nhau.

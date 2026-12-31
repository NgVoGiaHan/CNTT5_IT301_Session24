"""Ghép hai phụ kiện theo ngân sách của FPT Shop: danh mục luôn xếp tăng dần theo (giá, mã), dùng hai con trỏ."""
from bisect import bisect_left


def make_catalog():
    """Có sẵn. Danh mục phụ kiện: list (giá, mã, tên) ĐÃ xếp tăng dần theo (giá, mã)."""
    return [(90000, "FS204", "Dán màn hình"), (150000, "FS201", "Ốp lưng"), (250000, "FS207", "Cáp sạc nhanh"),
            (250000, "FS209", "Giá đỡ điện thoại"), (390000, "FS203", "Củ sạc 20W"), (490000, "FS206", "Chuột không dây"),
            (650000, "FS202", "Sạc dự phòng"), (890000, "FS205", "Tai nghe không dây")]


def money(value):
    """Có sẵn. 890000 -> "890.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_amount(text):
    """Có sẵn. Số tiền là số nguyên từ 1000 đến 50000000, cho phép dấu chấm ngăn cách; trả int."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or not 1000 <= int(t) <= 50000000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 đến 50000000")
    return int(t)


def exact_pair(catalog, budget):
    """Hai phụ kiện KHÁC NHAU có tổng giá đúng bằng budget, tìm bằng hai con trỏ: trả ((món rẻ hơn, món đắt hơn), số bước) hoặc (None, số bước). Số bước là số lần tính tổng.

    Ý tưởng: lo ở món rẻ nhất còn lại, hi ở món đắt nhất còn lại (danh mục xếp tăng dần theo giá). Mỗi bước tính
    tổng hai giá: bằng ngân sách thì xong; nhỏ hơn thì bỏ món lo; lớn hơn thì bỏ món hi. Dừng khi lo gặp hi
    nên một món không bao giờ ghép với chính nó.
    Độ phức tạp: thời gian O(n) (nhiều nhất n - 1 bước), bộ nhớ phụ O(1).
    """
    lo = 0
    hi = len(catalog) - 1
    steps = 0
    while lo < hi:
        steps += 1
        total = catalog[lo][0] + catalog[hi][0]
        if total == budget:
            return (catalog[lo], catalog[hi]), steps
        if total < budget:
            lo += 1  # ghép món lo với món đắt nhất còn lại vẫn thiếu: lo không thuộc cặp nào
        else:
            hi -= 1  # ghép món hi với món rẻ nhất còn lại đã vượt: hi không thuộc cặp nào
    return None, steps


def closest_pair(catalog, budget):
    """Hai phụ kiện khác nhau có tổng giá LỚN NHẤT mà không vượt budget, bằng hai con trỏ: trả (món rẻ hơn, món đắt hơn) hoặc None. Nhiều cặp cùng tổng thì giữ cặp gặp trước.

    Ý tưởng: cùng hai con trỏ như exact_pair, thêm "kỷ lục". Tổng không vượt ngân sách thì ghi kỷ lục khi
    LỚN HƠN HẲN kỷ lục hiện có (so chặt nên cặp gặp trước được giữ), rồi bỏ món lo: món hi là món đắt nhất còn lại
    nên đã là bạn ghép tốt nhất của lo. Tổng vượt ngân sách thì bỏ món hi. Tổng bằng đúng ngân sách thì dừng ngay
    vì không thể tốt hơn.
    Độ phức tạp: thời gian O(n), bộ nhớ phụ O(1).
    """
    lo = 0
    hi = len(catalog) - 1
    best = None
    best_total = 0
    while lo < hi:
        total = catalog[lo][0] + catalog[hi][0]
        if total <= budget:
            if total > best_total:
                best = (catalog[lo], catalog[hi])
                best_total = total
            if total == budget:
                return best
            lo += 1  # hi đã là bạn ghép lớn nhất có thể của lo, lo không thể cho tổng tốt hơn nữa
        else:
            hi -= 1  # tổng đã vượt ngay cả với món rẻ nhất còn lại: bỏ hi
    return best


def add_item(catalog, codes, price_text, code, name):
    """Thêm phụ kiện vào ĐÚNG CHỖ để danh mục vẫn xếp theo (giá, mã); codes là tập mã đang có (cập nhật luôn). Trả (bộ đã thêm, vị trí từ 0).

    Ý tưởng: kiểm tra lần lượt giá, mã (dạng FS và 3 chữ số, không trùng: tra tập codes), tên (1 đến 40 ký tự);
    chỉ khi mọi thứ hợp lệ mới thêm. Vị trí chèn tìm bằng bisect_left trên các bộ (giá, mã, tên): cùng giá thì xếp
    theo mã nên mã mới đứng đúng chỗ trong nhóm cùng giá.
    Độ phức tạp: thời gian O(n) (tìm vị trí O(log n) nhưng insert dịch các phần tử phía sau), bộ nhớ phụ O(1).
    """
    price = check_amount(price_text)
    clean_code = code.strip().upper()
    digits = clean_code[2:]
    if len(clean_code) != 5 or not clean_code.startswith("FS") or not (digits.isascii() and digits.isdigit()):
        raise ValueError("Mã phụ kiện phải có dạng FS và 3 chữ số")
    if clean_code in codes:
        raise ValueError(f"Mã phụ kiện đã có: {clean_code}")
    clean_name = name.strip()
    if not 1 <= len(clean_name) <= 40:
        raise ValueError("Tên phụ kiện phải có từ 1 đến 40 ký tự")
    item = (price, clean_code, clean_name)
    position = bisect_left(catalog, item)
    catalog.insert(position, item)
    codes.add(clean_code)
    return item, position

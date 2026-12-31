"""Nhập lô mã đơn giao hàng của Ahamove: phát hiện mã lặp bằng bảng băm, duyệt lô một lượt."""


def make_stock():
    """Có sẵn. Các mã đơn đã có trong hệ thống (list theo thứ tự nhập)."""
    return ["AH000101", "AH000102", "AH000105", "AH000109", "AH000112"]


def normalize(text):
    """Có sẵn. Chuẩn hóa mã đơn: bỏ khoảng trắng, viết hoa; mã đúng có dạng AH và 6 chữ số, sai thì báo lỗi."""
    code = text.strip().upper()
    if len(code) != 8 or code[:2] != "AH" or not code[2:].isdigit():
        raise ValueError("Mã đơn không hợp lệ: " + text.strip())
    return code


def parse_batch(text):
    """Tách chuỗi "AH000201, ah000202" thành list mã ĐÃ chuẩn hóa, giữ thứ tự và giữ cả mã lặp. Không có mã nào thì báo lỗi.

    Ý tưởng: tách theo dấu phẩy, bỏ các phần rỗng (dấu phẩy thừa), chuẩn hóa từng mã bằng normalize
    (mã sai dạng thì normalize báo lỗi ngay, nên cả lô không được nhập). Không loại mã lặp ở bước này.
    Độ phức tạp: O(n) cho n mã.
    """
    codes = [normalize(part) for part in text.split(",") if part.strip() != ""]
    if not codes:
        raise ValueError("Lô không có mã nào")
    return codes


def first_duplicate(codes):
    """Lần lặp ĐẦU TIÊN gặp khi duyệt codes từ trái sang: trả (vị trí lần đầu, vị trí lặp), vị trí tính từ 1; không lặp trả None. Duyệt một lượt.

    Ý tưởng: duyệt từng mã một lần, ghi nhớ mã đã gặp trong từ điển (mã -> vị trí lần đầu). TRA TRƯỚC, GHI SAU:
    mã đã có trong từ điển thì đây là lần lặp đầu tiên, trả ngay; chưa có thì ghi vị trí vào. Gặp lần lặp đầu thì
    dừng nên mã lặp ba lần vẫn báo lần lặp thứ nhất.
    Độ phức tạp: thời gian O(n) (tra và ghi từ điển trung bình O(1)), bộ nhớ phụ O(n).
    """
    first_seen = {}
    for position, code in enumerate(codes, start=1):
        if code in first_seen:
            return first_seen[code], position
        first_seen[code] = position
    return None


def import_batch(stock, known, codes):
    """Nhập lô: mã chưa có (kể cả so với các mã đứng trước trong cùng lô) được thêm vào cuối stock và vào tập known; trả (số mã đã thêm, list mã bị bỏ theo thứ tự gặp).

    Ý tưởng: duyệt lô một lượt; mã đã có trong known (từ hệ thống hoặc từ các mã trước trong cùng lô) thì bỏ vào list
    bị bỏ, chưa có thì thêm vào cuối stock và vào known ngay (để mã lặp phía sau trong lô bị bỏ). Hai cấu trúc
    stock và known luôn khớp nhau.
    Độ phức tạp: thời gian O(n) cho lô n mã (tra tập O(1)), không phụ thuộc số mã đã có trong hệ thống.
    """
    added = 0
    skipped = []
    for code in codes:
        if code in known:
            skipped.append(code)
        else:
            stock.append(code)
            known.add(code)
            added += 1
    return added, skipped


def position_of(positions, text):
    """positions là từ điển mã -> số thứ tự trong hệ thống (từ 1). Trả số thứ tự của mã (đã chuẩn hóa) hoặc None. Không duyệt list.

    Ý tưởng: chuẩn hóa mã (sai dạng thì báo lỗi) rồi tra thẳng từ điển; get trả None khi chưa có.
    Độ phức tạp: O(1) trung bình.
    """
    code = normalize(text)
    return positions.get(code)

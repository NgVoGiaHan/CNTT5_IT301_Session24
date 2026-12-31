"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove. Chạy: python main.py"""
from nhap_lo import make_stock, normalize, parse_batch, first_duplicate, import_batch, position_of


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def read_line(prompt):
    """Đọc một dòng; hết dữ liệu nhập thì trả None để chương trình dừng êm (không báo lỗi)."""
    try:
        return input(prompt)
    except EOFError:
        return None


def do_check_batch():
    """Chức năng 2: kiểm tra lô (không nhập vào hệ thống), báo lần lặp đầu tiên."""
    codes = parse_batch(read_line("Các mã (cách nhau bởi dấu phẩy): ") or "")
    result = first_duplicate(codes)
    if result is None:
        print(f"Lô {len(codes)} mã: không có mã lặp")
    else:
        first, repeat = result
        print(f"Lô {len(codes)} mã: mã thứ {repeat} lặp lại mã thứ {first} ({codes[first - 1]})")


def do_import(stock, known, positions):
    """Chức năng 3: nhập lô; chỉ khi cả lô hợp lệ mới nhập; giữ positions khớp với stock."""
    codes = parse_batch(read_line("Các mã (cách nhau bởi dấu phẩy): ") or "")
    before = len(stock)
    added, skipped = import_batch(stock, known, codes)
    for index in range(before, len(stock)):
        positions[stock[index]] = index + 1  # số thứ tự tính từ 1
    print(f"Đã nhập {added} mã, bỏ {len(skipped)} mã trùng")
    if skipped:
        print("Mã bị bỏ: " + ", ".join(skipped))


def do_lookup(positions):
    """Chức năng 4: tra vị trí một mã."""
    text = read_line("Mã đơn: ") or ""
    place = position_of(positions, text)
    code = normalize(text)
    if place is None:
        print(f"Chưa có mã {code}")
    else:
        print(f"Mã {code} ở vị trí {place}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Giữ tập known và từ điển positions song song với list stock."""
    stock = make_stock()
    known = set(stock)
    positions = {code: number for number, code in enumerate(stock, start=1)}
    while True:
        show_menu()
        choice = read_line("Chọn chức năng (1-5): ")
        if choice is None:
            break
        choice = choice.strip()
        if choice == "5":
            print(f"Hệ thống có {len(stock)} mã. Tạm biệt!")
            break
        try:
            if choice == "1":
                for number, code in enumerate(stock, start=1):
                    print(f"{number}. {code}")
                print(f"Có {len(stock)} mã")
            elif choice == "2":
                do_check_batch()
            elif choice == "3":
                do_import(stock, known, positions)
            elif choice == "4":
                do_lookup(positions)
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()

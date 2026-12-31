"""Chương trình menu dòng lệnh ghép phụ kiện theo ngân sách FPT Shop. Chạy: python main.py"""
from ghep_phu_kien import make_catalog, money, check_amount, exact_pair, closest_pair, add_item


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT SHOP - GHÉP PHỤ KIỆN THEO NGÂN SÁCH =====")
    print("1. Xem danh mục")
    print("2. Ghép vừa đúng ngân sách")
    print("3. Ghép sát ngân sách nhất")
    print("4. Thêm phụ kiện")
    print("5. Thoát")


def label(pair):
    """Có sẵn. "FS201 Ốp lưng (150.000đ) + FS202 Sạc dự phòng (650.000đ)"."""
    return " + ".join("%s %s (%s)" % (code, name, money(price)) for price, code, name in pair)


def read_line(prompt):
    """Đọc một dòng; hết dữ liệu nhập thì trả None để chương trình dừng êm (không báo lỗi)."""
    try:
        return input(prompt)
    except EOFError:
        return None


def do_exact(catalog):
    """Chức năng 2: ghép vừa đúng ngân sách."""
    budget = check_amount(read_line("Ngân sách: ") or "")
    pair, steps = exact_pair(catalog, budget)
    if pair is None:
        print(f"{money(budget)}: không có hai món nào vừa đúng, {steps} bước")
    else:
        print(f"{money(budget)}: {label(pair)}, {steps} bước")


def do_closest(catalog):
    """Chức năng 3: ghép sát ngân sách nhất (tổng lớn nhất không vượt)."""
    budget = check_amount(read_line("Ngân sách: ") or "")
    pair = closest_pair(catalog, budget)
    if pair is None:
        print(f"{money(budget)}: không đủ mua hai món")
    else:
        spare = budget - pair[0][0] - pair[1][0]
        print(f"{money(budget)}: {label(pair)}, còn dư {money(spare)}")


def do_add(catalog, codes):
    """Chức năng 4: thêm phụ kiện đúng chỗ."""
    price_text = read_line("Giá: ") or ""
    code = read_line("Mã phụ kiện: ") or ""
    name = read_line("Tên phụ kiện: ") or ""
    item, position = add_item(catalog, codes, price_text, code, name)
    print(f"Đã thêm {item[1]} ở vị trí {position + 1}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    catalog = make_catalog()
    codes = {row[1] for row in catalog}
    while True:
        show_menu()
        choice = read_line("Chọn chức năng (1-5): ")
        if choice is None:
            break
        choice = choice.strip()
        if choice == "5":
            print(f"Danh mục có {len(catalog)} phụ kiện. Tạm biệt!")
            break
        try:
            if choice == "1":
                for number, (price, code, name) in enumerate(catalog, start=1):
                    print(f"{number}. {code} | {name} | {money(price)}")
                print(f"Có {len(catalog)} phụ kiện")
            elif choice == "2":
                do_exact(catalog)
            elif choice == "3":
                do_closest(catalog)
            elif choice == "4":
                do_add(catalog, codes)
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()

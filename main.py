"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""
from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """Chức năng 1: mỗi thuốc một dòng "<i>. <mã> | <tên> | <số hộp> hộp", rồi "Đang lưu <size>/<capacity> ô, đã chép <copies> lần"."""
    for idx, drug in enumerate(shelf.items(), start=1):
        code, name, boxes = drug
        print(f"{idx}. {code} | {name} | {boxes} hộp")
    print(f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, đã chép {shelf.copies} lần")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shelf = make_shelf()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_shelf(shelf)
        elif choice == "2":
            code = input("Mã thuốc: ")
            name = input("Tên thuốc: ")
            qty_text = input("Số hộp: ")
            try:
                mode, drug = receive(shelf, code, name, qty_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                if mode == "cộng":
                    print(f"Đã cộng thêm {drug[0]}: còn {drug[2]} hộp.")
                else:
                    print(f"Đã thêm mới {drug[0]}: còn {drug[2]} hộp.")
        elif choice == "3":
            code = input("Mã thuốc: ")
            shelf.checks = 0
            idx = shelf.find(code)
            checks = shelf.checks
            if idx is not None:
                drug = shelf.get(idx)
                print(f"Vị trí {idx + 1}: {drug[1]}, còn {drug[2]} hộp (so sánh {checks} mã).")
            else:
                print(f"Không có thuốc này (so sánh {checks} mã).")
        elif choice == "4":
            code = input("Mã thuốc: ")
            qty_text = input("Số hộp: ")
            try:
                drug = sell(shelf, code, qty_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã bán {drug[0]}: còn {drug[2]} hộp.")
        elif choice == "5":
            print("Đã đóng quầy. Chúc sức khỏe!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
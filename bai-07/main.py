"""Chương trình menu dòng lệnh hành trình Vietnam Airlines. Chạy: python main.py"""
from hanh_trinh import make_route, add_airport, reverse_v1, reverse_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETNAM AIRLINES - HÀNH TRÌNH NHIỀU CHẶNG =====")
    print("1. Xem hành trình")
    print("2. Thêm sân bay")
    print("3. Đảo chiều hành trình")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            print(route.to_text())
        elif choice == "2":
            text = input("Mã sân bay: ")
            try:
                code = add_airport(route, text)
                print(f"Đã thêm {code}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            print("1. Giải pháp 1  2. Giải pháp 2")
            sub = input("Chọn giải pháp: ").strip()
            if sub == "1":
                reverse_v1(route)
                print(f"Chiều về: {route.to_text()}")
            elif sub == "2":
                reverse_v2(route)
                print(f"Chiều về: {route.to_text()}")
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms1, ms2 in benchmark(SIZES):
                print(f"{n} | {ms1:.2f} | {ms2:.2f}")
        elif choice == "5":
            print("Chúc quý khách thượng lộ bình an!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

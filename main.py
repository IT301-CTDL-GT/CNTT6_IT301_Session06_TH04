"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    value = input(prompt).strip()
    try:
        return int(value)
    except ValueError as error:
        raise ValueError("Vị trí phải là số nguyên") from error


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            return

        try:
            numeric_choice = int(choice)
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if numeric_choice == 1:
            if route:
                print(" -> ".join(
                    f"{index}. {name}" for index, name in enumerate(route, start=1)
                ))
            else:
                print("Lộ trình đang trống.")
        elif numeric_choice == 2:
            try:
                position = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                shifted_count = insert_stop(route, position, name)
                print(
                    f"Đã chèn vào vị trí {position} "
                    f"(dịch {shifted_count} điểm)."
                )
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif numeric_choice == 3:
            try:
                position = read_pos("Vị trí xóa: ")
                name, shifted_count = remove_stop(route, position)
                print(f"Đã xóa {name} (dịch {shifted_count} điểm).")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif numeric_choice == 4:
            print("1. Đảo ngược  2. Bắt đầu từ điểm thứ k")
            sub_choice = input("Chọn thao tác: ").strip()
            if sub_choice == "1":
                swap_count = reverse_route(route)
                print(f"Đã đảo ngược ({swap_count} lần đổi chỗ).")
            elif sub_choice == "2":
                try:
                    position = read_pos("Vị trí bắt đầu: ")
                    swap_count = rotate_route(route, position)
                    print(f"Đã xoay ({swap_count} lần đổi chỗ).")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            else:
                print("Lựa chọn không hợp lệ.")
        elif numeric_choice == 5:
            print("Chúc tài xế giao hàng thuận lợi!")
            return
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()

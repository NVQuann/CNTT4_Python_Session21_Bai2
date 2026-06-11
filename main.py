import sys
import pos_logic as pos

def print_menu():
    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")

def handle_add_to_order():
    print("\n--- THÊM MÓN VÀO GIỎ ---")
    drink_code = input("Nhập mã đồ uống: ")
    quantity_str = input("Nhập số lượng: ")

    try:
        pos.add_to_order(drink_code, quantity_str)
    except ValueError:
        print("Vui lòng nhập số lượng là một số nguyên!")
    except pos.ItemNotFoundError:
        print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
    except pos.InvalidQuantityError:
        print("Số lượng phải lớn hơn 0!")

def run():
    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            pos.view_menu()
        elif choice == "2":
            handle_add_to_order()
        elif choice == "3":
            pos.view_order()
        elif choice == "4":
            pos.checkout()
        elif choice == "5":
            pos.exit_system()
            sys.exit(0)
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    run()
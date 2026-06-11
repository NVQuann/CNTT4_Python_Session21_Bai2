import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000},
}

current_order = []

class ItemNotFoundError(Exception):
    pass

class InvalidQuantityError(Exception):
    pass

def view_menu():
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, item in DRINK_MENU.items():
        print(f"[{code}] - {item['name']} - {item['price']:,} VNĐ")

def add_to_order(drink_code, quantity_str):
    code = str(drink_code).strip().upper()

    if code not in DRINK_MENU:
        logger.warning("ItemNotFoundError - Code: %s", code)
        raise ItemNotFoundError()
    
    try:
        quantity = int(quantity_str)
    except ValueError:
        logger.error("ValueError - Invalid quantity input")
        raise

    if quantity <= 0:
        logger.warning("InvalidQuantityError - Quantity: %d", quantity)
        raise InvalidQuantityError()

    current_order.append({"code": code, "quantity": quantity})
    logger.info("Added %d of %s to order", quantity, code)
    print(f"Đã thêm {quantity} x {DRINK_MENU[code]['name']} vào giỏ hàng.")

def calculate_total(order):
    total = 0
    for item in order:
        price = DRINK_MENU[item["code"]]["price"]
        total += price * item["quantity"]
    return total

def view_order():
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    header = f"{'Mã SP':<6}| {'Tên đồ uống':<22}| {'Đơn giá':<10}| {'Số lượng':<10}| Thành tiền"
    separator = "-" * 64
    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(header)
    print(separator)

    for item in current_order:
        code = item["code"]
        quantity = item["quantity"]
        price = DRINK_MENU[code]["price"]
        subtotal = price * quantity
        name = DRINK_MENU[code]["name"]
        print(f"{code:<6}| {name:<22}| {price:<10,}| {quantity:<10}| {subtotal:,} VNĐ")

    print(separator)
    print(f"Tổng tiền cần thanh toán: {calculate_total(current_order):,} VNĐ")

def checkout():
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    total = calculate_total(current_order)
    print("\n--- THANH TOÁN ---")
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")
    confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ").strip().lower()

    if confirm == "y":
        print("Thanh toán thành công.")
        logger.info("Checkout successful")
        current_order.clear()
        print("Giỏ hàng đã được làm trống.")
    elif confirm == "n":
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")

def exit_system():
    logger.info("Cashier logged out. System shutdown.")
    print("Đã thoát ca làm việc. Hẹn gặp lại!")
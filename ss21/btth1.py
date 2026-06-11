import logging

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass

class Wallet:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount): 
        if amount <= 0:
            raise InvalidAmountError(
                f"Attempted to process {amount} VND."
            )

        self.balance += amount

        logging.info(
            "Deposit successful: +%s VND. "
            "Current Balance: %s",
            amount,
            self.balance
        )

    def transfer(self, phone, amount):
        if amount <= 0:
            raise InvalidAmountError(
                f"Attempted to process {amount} VND."
            )

        if amount > self.balance:
            raise InsufficientBalanceError(
                f"Attempted to transfer "
                f"{amount} VND with balance "
                f"{self.balance} VND."
            )

        if amount >= 10000000:
            logging.warning(
                "High value transaction detected: "
                "%s VND to %s",
                amount,
                phone
            )

        self.balance -= amount

        logging.info(
            "Transfer successful: -%s VND to %s. "
            "Current Balance: %s",
            amount,
            phone,
            self.balance
        )

    def get_balance(self):
        logging.info(
            "Balance checked. Current Balance: %s", self.balance)
        return self.balance


def read_amount(message):
    while True:
        try:
            amount = int(input(message))
            return amount

        except ValueError:
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error( "ValueError: Invalid numeric input." )


def is_valid_phone(phone):
    return phone.isdigit() and len(phone) == 10


def deposit_money(wallet):
    print("\n--- NẠP TIỀN VÀO VÍ ---")

    try:
        amount = read_amount("Nhập số tiền cần nạp: " )
        wallet.deposit(amount)
        print(f"\nNạp tiền thành công: +{amount:,} VND")
        print(f"Số dư hiện tại: {wallet.balance:,} VND")

    except InvalidAmountError as error:
        print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
        logging.error( "InvalidAmountError: %s",error)


def transfer_money(wallet):
    print("\n--- CHUYỂN TIỀN ---")

    phone = input("Nhập số điện thoại người nhận: ")

    if not is_valid_phone(phone):
        print("Lỗi: Số điện thoại phải gồm đúng 10 chữ số.")
        return

    try:
        amount = read_amount( "Nhập số tiền cần chuyển: ")

        wallet.transfer(phone, amount)
        print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")
        print(f"Số tiền đã chuyển: {amount:,} VND")
        print(f"Số dư còn lại: {wallet.balance:,} VND")

    except InvalidAmountError as error:
        print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
        logging.error("InvalidAmountError: %s",error)

    except InsufficientBalanceError as error:
        print("\nGiao dịch thất bại: Số dư của bạn không đủ.")
        print(f"Số dư hiện tại: {wallet.balance:,} VND" )
        logging.error("InsufficientBalanceError: %s",error)

def show_logs():
    print("\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")

    try:
        with open("momo_transactions.log","r",encoding="utf-8") as file:
            lines = file.readlines()

        if not lines:
            print(
                "Chưa có lịch sử giao dịch nào trong hệ thống.")
            return

        recent_logs = lines[-5:]

        for index, log in enumerate(
            recent_logs,
            start=1
        ):
            print(f"{index}. {log.strip()}")

    except FileNotFoundError:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")


def show_balance(wallet):
    balance = wallet.get_balance()

    print("\n--- SỐ DƯ VÍ MOMO ---")

    print(f"Số dư hiện tại: {balance:,} VND")


def shutdown_system():
    logging.info("System shutdown")
    print("\nCảm ơn bạn đã sử dụng dịch vụ.")


def main():
    wallet = Wallet()

    while True:
        choice = input("""
        ========== VÍ MOMO GIẢ LẬP ==========
        1. Nạp tiền vào ví
        2. Chuyển tiền
        3. Xem lịch sử hệ thống
        4. Xem số dư tài khoản
        5. Thoát chương trình
        =====================================
""")

        match choice:
            case "1":
                deposit_money(wallet)
            case "2":
                transfer_money(wallet)
            case "3":
                show_logs()
            case "4":
                show_balance(wallet)
            case "5":
                shutdown_system()
                break
            case _:
                print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
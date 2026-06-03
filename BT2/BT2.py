atm_vault_balance = 50000000      
user_account_balance = 10000000

def display_balances():
    """
    Hiển thị số dư tài khoản của người dùng và số dư tiền mặt trong cây ATM (Debug).
    
    Arguments: None
    Returns: None
    """
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,.0f} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,.0f} VND")

def deposit_money(amount):
    """
    Thực hiện nạp tiền vào tài khoản người dùng và cập nhật quỹ ATM.
    
    Arguments:
        amount (int): Số tiền người dùng muốn nạp.
    Returns:
        bool: True nếu nạp tiền thành công, False nếu số tiền không hợp lệ.
    """
    global user_account_balance, atm_vault_balance

    if amount <= 0:
        print("Số tiền không hợp lệ.")
        return False
    
    user_account_balance += amount
    atm_vault_balance += amount
    return True

def check_withdrawal_rules(amount):
    """
    Kiểm tra các quy tắc và điều kiện để rút tiền.
    
    Arguments:
        amount (int): Số tiền khách hàng yêu cầu rút.
    Returns:
        str: Trạng thái kiểm tra ("INVALID_AMOUNT", "INVALID_MULTIPLIER", 
             "ATM_OUT_OF_CASH", "INSUFFICIENT_FUNDS", "OK")
    """
    if amount <= 0:
        return "INVALID_AMOUNT"
    
    if amount % 50000 != 0:
        return "INVALID_MULTIPLIER"
    
    if amount > atm_vault_balance: 
        return "ATM_OUT_OF_CASH"
    
    fee = 1100
    total_deduction = amount + fee

    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    
    return "OK"

def execute_withdrawal(total_deduction, amount_to_dispense):
    """
    Thực hiện trừ tiền trên hệ thống sau khi đã qua các bước kiểm tra thành công.
    
    Arguments:
        total_deduction (int): Tổng số tiền bị trừ khỏi tài khoản (gồm cả phí).
        amount_to_dispense (int): Số tiền mặt vật lý máy ATM sẽ nhả ra.
    Returns:
        None
    """
    global user_account_balance, atm_vault_balance
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense

def main():
    """
    Hàm điều hướng chính, duy trì vòng lặp giao diện dòng lệnh (CLI) của ATM.
    
    Arguments: None
    Returns: None
    """
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        
        choice = input("Vui lòng chọn giao dịch (1-4): ")
        match choice:
            case "1":
                display_balances()

            case "2":
                print("\n--- NẠP TIỀN ---")
                amount_str = input("Nhập số tiền muốn nạp: ")

                if amount_str.isdigit():
                    amount = int(amount_str)
                    if deposit_money(amount):
                        print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,.0f} VND")
                else:
                    print("Số tiền không hợp lệ.")
            
            case "3":
                print("\n--- RÚT TIỀN ---")
                amount_str = input("Nhập số tiền cần rút: ")

                if amount_str.isdigit():
                    amount = int(amount_str)
                    status = check_withdrawal_rules(amount)

                    if status == "INVALID_AMOUNT":
                        print("Số tiền không hợp lệ")
                    elif status == "INVALID_MULTIPLIER":
                        print("Số tiền rút phải là bội số của 50,000")
                    elif status == "ATM_OUT_OF_CASH":
                        print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ")
                    elif status == "INSUFFICIENT_FUNDS":
                        print("Giao dịch thất bại: Số dư tài khoản của bạn không đủ")
                    elif status == "OK":
                        fee = 1100
                        total_deduction = amount + fee
                        print("Giao dịch đang xử lý...")
                        execute_withdrawal(total_deduction, amount)
                        
                        print(f"Phí giao dịch: {fee:,.0f} VND")
                        print(f"Bạn đã rút thành công {amount:,.0f} VND")
                        print(f"Số dư tài khoản còn lại: {user_account_balance:,.0f} VND")
                else:
                    print("Số tiền không hợp lệ.")
            
            case "4":
                print("\nCảm ơn quý khách đã sử dụng dịch vụ!")
                break

            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")

main()
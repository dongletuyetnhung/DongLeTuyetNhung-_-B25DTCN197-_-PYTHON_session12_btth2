saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True :
    choice = input("""
            ===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
            1. Xem danh sách sổ tiết kiệm
            2. Mở sổ tiết kiệm mới
            3. Cập nhật thông tin sổ tiết kiệm
            4. Tất toán hoặc xóa sổ tiết kiệm
            5. Tính lãi dự kiến khi đến hạn
            6. Kiểm tra điều kiện rút trước hạn
            7. Thoát chương trình  
            mời bạn nhập lựa chọn(1-7): """)
    
    if choice == "7" :
        print("thoát chương trình")
        break
    if not choice.isdigit() :
        print("lựa chọn không hợp lệ! vui lòng nhập lại")
        continue 
    if choice == "1" :
        for index,techbank in enumerate(saving_accounts, start= 1) :
            if techbank == "" :
                print("danh sách sổ tiết kiệm đang trống")
            else: 
                print(f"{index}. Mã sổ: {techbank["account_id"]} | Khách hàng: {techbank["customer_name"]} | số tiền gửi: {techbank["balance"]} | kỳ hạn: {techbank["term_months"]} | lãi suất: {techbank["interest_rate"]} | trạng thái: {techbank["status"]}")
    if choice == "2" :
            while True:
                techbank_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()

                exist = False

                for techbank in saving_accounts:
                    if techbank_id == techbank["account_id"]:
                        exist = True
                        break
                if exist:
                    print("Mã sổ tiết kiệm đã tồn tại!")
                else:
                    break
                
            while True:
                techbank_name = input("Nhập tên khách hàng: ").strip()

                if len(techbank_name) == 0:
                    print("Tên khách hàng không được để trống!")
                else:
                    break
                
            while True:
                send_money = input("Nhập số tiền gửi: ")

                if not send_money.isdigit():
                    print("Số tiền gửi không hợp lệ!")
                    continue

                send_money = int(send_money)

                if send_money <= 0:
                    print("Số tiền gửi phải lớn hơn 0!")
                else:
                    break
                
            while True:
                send_term = input("Nhập kỳ hạn gửi theo tháng: ")

                if not send_term.isdigit():
                    print("Kỳ hạn không hợp lệ!")
                    continue

                send_term = int(send_term)

                if send_term not in [3, 6, 12]:
                    print("Chỉ được chọn 3, 6 hoặc 12 tháng!")
                else:
                    break
              
            while True:
                rate = input("Nhập lãi suất năm : ")

                try:
                    rate = float(rate)

                    if rate <= 0:
                        print("Lãi suất phải lớn hơn 0!")
                    else:
                        break

                except:
                    print("Lãi suất không hợp lệ!")  
            saving_accounts.append({
                "account_id": techbank_id,
                "customer_name": techbank_name,
                "balance": send_money,
                "term_months": send_term,
                "interest_rate": rate,
                "status": "active"    
                    })

            print("Mở sổ tiết kiệm thành công!")   
            
    if choice == "3":

        account_id = input(
            "Nhập mã sổ tiết kiệm cần cập nhật: "
        ).strip().upper()

        found = False

        for account in saving_accounts:

            if account["account_id"] == account_id:

                found = True

                if account["status"] == "closed":
                    print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                    break

                while True:
                    customer_name = input(
                        "Nhập tên khách hàng mới: "
                    ).strip()

                    if customer_name == "":
                        print("Tên khách hàng không được để trống")
                    else:
                        break

                while True:
                    balance = input("Nhập số tiền gửi mới: ")

                    if not balance.isdigit() or int(balance) <= 0:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    else:
                        balance = int(balance)
                        break

                while True:
                    term_months = input(
                        "Nhập kỳ hạn mới theo tháng: "
                    )

                    if not term_months.isdigit() or int(term_months) <= 0:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    else:
                        term_months = int(term_months)
                        break

                while True:
                    try:
                        interest_rate = float(
                            input("Nhập lãi suất năm mới: ")
                        )

                        if interest_rate <= 0:
                            print("Lãi suất không hợp lệ!")
                        else:
                            break

                    except:
                        print("Lãi suất không hợp lệ!")

                account["customer_name"] = customer_name
                account["balance"] = balance
                account["term_months"] = term_months
                account["interest_rate"] = interest_rate

                print("Cập nhật thành công!")
                break

        if not found:
            print("Không tìm thấy mã sổ tiết kiệm!")

    
    if choice == "4":

        account_id = input(
            "Nhập mã sổ tiết kiệm cần tất toán/xóa: "
        ).strip().upper()

        found = False

        for account in saving_accounts:

            if account["account_id"] == account_id:

                found = True
                account["status"] = "closed"

                print("Tất toán sổ tiết kiệm thành công!")
                break

        if not found:
            print("Không tìm thấy mã sổ tiết kiệm!")

    
    if choice == "5":

        account_id = input(
            "Nhập mã sổ tiết kiệm cần tính lãi: "
        ).strip().upper()

        found = False

        for account in saving_accounts:

            if account["account_id"] == account_id:

                found = True

                if account["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    break

                interest = (
                    account["balance"]
                    * account["interest_rate"]
                    / 100
                    * account["term_months"]
                    / 12
                )

                total = account["balance"] + interest

                print(f"Tiền lãi dự kiến: {interest:,.0f}")
                print(f"Tổng tiền nhận: {total:,.0f}")
                break

        if not found:
            print("Không tìm thấy mã sổ tiết kiệm!")

    
    if choice == "6":

        account_id = input(
            "Nhập mã sổ tiết kiệm cần kiểm tra: "
        ).strip().upper()

        found = False

        for account in saving_accounts:

            if account["account_id"] == account_id:

                found = True

                if account["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    break

                while True:

                    sent_months = input(
                        "Nhập số tháng thực gửi: "
                    )

                    if (
                        not sent_months.isdigit()
                        or int(sent_months) <= 0
                    ):
                        print("Số tháng thực gửi không hợp lệ!")
                    else:
                        sent_months = int(sent_months)
                        break

                if sent_months < account["term_months"]:

                    applied_rate = 0.5

                    print("Khách hàng rút trước hạn")

                else:

                    applied_rate = account["interest_rate"]

                    print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")

                interest = (
                    account["balance"]
                    * applied_rate
                    / 100
                    * sent_months
                    / 12
                )

                total = account["balance"] + interest

                print(f"Lãi suất áp dụng: {applied_rate}%")
                print(f"Tiền lãi thực nhận: {interest:,.0f}")
                print(f"Tổng tiền thực nhận: {total:,.0f}")

                break

        if not found:
            print("Không tìm thấy mã sổ tiết kiệm!")    
                
            
                        
                            
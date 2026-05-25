raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
        choice = int(input("""
            ===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
            1. Hiển thị chuỗi dữ liệu gốc
            2. Chuẩn hóa dữ liệu và in báo cáo
            3. Tìm kiếm nhân viên theo mã ID
            4. Thoát chương trình
            Vui lòng nhập lựa chọn của bạn: """).strip())
        print()


        if choice == 1:
            print("Toàn bộ dữ liệu gốc là: ")
            print(raw_data)

        elif choice == 2:
            print("KẾT QUẢ CHUẨN HÓA DỮ LIỆU:")
            print(f"{'ID':<10} {'Họ tên':<20} {'Phòng ban':<15} {'Số điện thoại':<20}")
   

            employees = raw_data.strip().split("|")
            
            for emp in employees:
                if not emp.strip():
                    continue
                data = emp.strip().split(";")
                if len(data) < 4:
                    continue
                    
                emp_id = data[0].strip().upper()
                name = data[1].strip().title()
                dept = data[2].strip().upper()
                phone = data[3].strip()

                clean_phone = phone.replace("-", "")
                if clean_phone.isdigit():
                    masked_phone = "******" + clean_phone[-4:]
                else:
                    masked_phone = "Invalid Format"
                
                print(f"{emp_id:<10} {name:<20} {dept:<15} {masked_phone:<20}")

        elif choice == 3:
            search = input("Nhập mã nhân viên cần tìm: ").strip().upper()
            found = False
            
            employees = raw_data.strip().split("|")
            for emp in employees:
                if not emp.strip():
                    continue
                data = emp.strip().split(";")
                if len(data) < 4:
                    continue
                    
                emp_id = data[0].strip().upper()
                if emp_id == search:
                    name = data[1].strip().title()
                    dept = data[2].strip().upper()
                    phone = data[3].strip()
                    clean_phone = phone.replace("-", "")
                    
                    if clean_phone.isdigit():
                        masked_phone = "******" + clean_phone[-4:]
                    else:
                        masked_phone = "Invalid Format"
                    
                    print("\nTHÔNG TIN NHÂN VIÊN TÌM THẤY:")
                    print("Mã ID     :", emp_id)
                    print("Họ và tên :", name)
                    print("Phòng ban :", dept)
                    print("SĐT       :", masked_phone)
                    found = True
                    break
            
            if not found:
                print("\nKhông tìm thấy nhân viên")

        elif choice == 4:
            print("Thoát chương trình!")
            break
            
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 4.")


 # replace() dùng để làm gì?

# Tác dụng: Thay thế một chuỗi con bằng một chuỗi khác.


# isdigit() dùng để làm gì?

# Tác dụng: Kiểm tra xem chuỗi có phải toàn bộ là chữ số hay không.

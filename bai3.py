choice = 0 
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
while choice != 4:
    choice = int(input("""
            ===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
            1. Hiển thị chuỗi dữ liệu gốc
            2. Chuẩn hóa dữ liệu và in báo cáo
            3. Tìm kiếm nhân viên theo mã ID
            4. Thoát chương trình
            vui lòng nhập lựa chọn của bạn:  """))
    print()
    data_revert = raw_data.strip().split(";")
    id = data_revert[0].strip().upper()
    employes = data_revert[1].strip().title()
    department = data_revert[2].strip().upper()
    phone = data_revert[3].strip()

    if choice == 1:
        print("toàn bộ dữ liệu gốc là: ")
        print(raw_data)

    elif choice == 2:
            
            print("KẾT QUẢ CHUẨN HÓA DỮ LIỆU:")
            print(f"{'ID':<10} {'Họ tên':<20} {'Phòng ban':<15} {'Số điện thoại':<20}")


            clean_phone = phone.replace("-", "")
            if clean_phone.isdigit():
                masked_phone = "******" + clean_phone[-4:]
            else:
                masked_phone = "Invalid Format"
            
            print(f"{id:<10} {employes:<20} {department:<15} {masked_phone:<20}")

    elif choice == 3:
        search = input("Nhập mã nhân viên cần tìm: ").strip().upper()
        found = False
        
        lines = raw_data.strip().split("\n")
        for line in lines:
            if not line.strip():
                continue
            parts = line.strip().split("|")
            if len(parts) != 4:
                continue
                
            emp_id = parts[0].strip().upper()
            if emp_id == search:
                full_name = parts[1].strip().title()
                dept = parts[2].strip().upper()
                phone = parts[3].strip()
                clean_phone = phone.replace("-", "")
                
                if clean_phone.isdigit():
                    masked_phone = "******" + clean_phone[-4:]
                else:
                    masked_phone = "Invalid Format"
                
                print("\nTHÔNG TIN NHÂN VIÊN TÌM THẤY:")
                print("Mã ID     :", emp_id)
                print("Họ và tên :", full_name)
                print("Phòng ban :", dept)
                print("SĐT       :", masked_phone)
                found = True
                break
        
        if not found:
            print("\nKhông tìm thấy nhân viên")


# replace() dùng để làm gì?

# Tác dụng: Thay thế một chuỗi con bằng một chuỗi khác.


# isdigit() dùng để làm gì?

# Tác dụng: Kiểm tra xem chuỗi có phải toàn bộ là chữ số hay không.


    elif choice == 4:
        print("thoát chương trình !")
        break
    else:
        print("lỗi cú pháp ! vui lòng nhập lại !")
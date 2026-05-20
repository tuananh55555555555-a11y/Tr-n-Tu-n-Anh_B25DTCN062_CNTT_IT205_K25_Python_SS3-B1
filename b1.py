print(" -- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG -- ")

# Khoi tạo chiếc hộp dựng tổng tiền
total_budget = 0

# Vòng Lặp chạy 3 Lần dể nhập Lương cho 3 nhân viên
for employee_number in range(1, 4):


    print("Đang xu ly nhan vien so", employee_number)
    # Nhập mức Lưỡng1x
    salary = int(input(" Nhập mức lương (VNĐ): "))

    # Thuc hien thao tac cong don tien vao chiec hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print(" KET QUA: TONG NGAN SACH CAN CHUAN BI LA:", total_budget, "VND")
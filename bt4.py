# Nhập số lượng chi nhánh
num_branches = int(input("Nhập số lượng chi nhánh: "))

for b in range(num_branches):
    print(f"\nChi nhánh {b + 1}:")
    # Mỗi chi nhánh có 2 lớp
    for c in range(2):
        # Bẫy 1: Nhập và kiểm tra dữ liệu hợp lệ (dùng while để nhập lại)
        while True:
            students = int(input(f"  Nhập số học viên đi học của lớp {c + 1}: "))
            if students < 0:
                print("  Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break # Dữ liệu hợp lệ, thoát vòng lặp while
        
        # Bẫy 2: Lớp vắng toàn bộ
        if students == 0:
            print(f"  Chi nhánh {b + 1} - Lớp {c + 1}: Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue
        
        # Đánh giá trạng thái
        if students >= 20:
            print(f"  Chi nhánh {b + 1} - Lớp {c + 1}: Lớp học ổn định")
        else:
            print(f"  Chi nhánh {b + 1} - Lớp {c + 1}: Lớp cần được nhắc nhở theo dõi")
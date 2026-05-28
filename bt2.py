# Giả sử ta có 3 chi nhánh, mỗi chi nhánh có 3 lớp
num_branches = 3
num_classes = 3

for b in range(num_branches):
    # ĐẶT BIẾN TỔNG Ở ĐÂY ĐỂ RESET VỀ 0 MỖI KHI SANG CHI NHÁNH MỚI
    total_students = 0
    
    print(f"Nhập số lượng học viên cho Chi nhánh {b + 1}:")
    for c in range(num_classes):
        students = int(input(f"  Lớp {c + 1}: "))
        total_students += students
        
    # In kết quả sau khi cộng xong từng chi nhánh
    print(f"Chi nhánh {b + 1}: {total_students} học viên")
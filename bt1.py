# Giả sử ta có 3 chi nhánh và 3 tháng
num_branches = 3
months = 3

# Lưu trữ dữ liệu
revenue_data = []

# Nhập dữ liệu theo đúng cấu trúc: Chi nhánh -> Tháng
for b in range(num_branches):
    branch_revenue = []
    print(f"Nhập doanh thu cho Chi nhánh {b + 1}:")
    for m in range(months):
        rev = int(input(f"  Tháng {m + 1}: "))
        branch_revenue.append(rev)
    revenue_data.append(branch_revenue)

# Hiển thị báo cáo
print("\n-------------- Kết quả --------------")
for b in range(num_branches):
    for m in range(months):
        print(f"Chi nhánh {b + 1}, tháng {m + 1}: {revenue_data[b][m]} triệu đồng")
# Nhập số lượng phòng
num_rooms = int(input("Nhập số lượng phòng học cần kiểm tra: "))

# Bẫy 1: Kiểm tra số lượng phòng
if num_rooms <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for i in range(num_rooms):
        print(f"\nNhập thông tin cho phòng thứ {i+1}:")
        rows = int(input("Số hàng: "))
        cols = int(input("Số ghế mỗi hàng: "))

        # Bẫy 3: Phòng quá lớn
        if rows > 10 or cols > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break # Dừng toàn bộ chương trình

        # Bẫy 2: Dữ liệu không hợp lệ
        if rows <= 0 or cols <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue # Bỏ qua phòng này, sang phòng tiếp theo

        # In sơ đồ phòng (Nested Loop)
        print(f"Sơ đồ phòng {i+1}:")
        for r in range(rows):
            for c in range(cols):
                print("*", end="")
            print() # Xuống dòng sau mỗi hàng
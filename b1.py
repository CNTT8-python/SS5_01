branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3  # 3 tháng gần nhất

for branch in range(1, branch_count + 1):
    print(f"\n--- Nhập doanh thu cho Chi nhánh {branch} ---")
    
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Tháng {month}: "))
        
        # In trực tiếp dòng kết quả ra màn hình ngay sau khi nhập xong tháng đó
        print(f"-> Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng")
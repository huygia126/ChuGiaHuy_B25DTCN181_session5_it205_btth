
so_luong = int(input("Nhập số lượng nhân viên cần kiểm tra: "))


for i in range(1, so_luong + 1):
    print(f"\n--- Nhân viên số {i} ---")
    ten = input("Nhập tên nhân viên: ")
    ngay_cong = int(input("Nhập số ngày làm việc (0 -> 22): "))
    
 
    if ngay_cong < 0 or ngay_cong > 22:
        print("Dữ liệu không hợp lệ")
        continue  
        
    
    if ngay_cong == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        
   
    print("Biểu đồ ngày làm việc: ", end="")
    for star in range(ngay_cong):
        print("*", end="")
    print()  
    
   
    if ngay_cong >= 18:
        print("Đánh giá: Làm việc chăm chỉ")
    elif ngay_cong < 10:
        print("Đánh giá: Làm việc ít")
    else:
        print("Đánh giá: Làm việc bình thường")
# dung finput để nhập dữ liệu 
# kiểu dữ liệu đều là STR 
# kiểu dữ liệu theo yêu cầu là :
# Mã bệnh nhân	:str
# Nhiệt độ	:float
# Nhịp tim	:int
# Giải pháp 1 — Ép kiểu trực tiếp khi nhập:
#    temperature = float(input("Nhập nhiệt độ: "))
#   heart_rate = int(input("Nhập nhịp tim: "))
# Giải pháp 2 — Lưu chuỗi trước rồi ép kiểu sau
#   temperature_input = input("Nhập nhiệt độ: ")
#   heart_rate_input = input("Nhập nhịp tim: ")
#   temperature = float(temperature_input)
#   heart_rate = int(heart_rate_input)

# Tiêu chí  	                 Giải pháp 1	      Giải pháp 2
# Số lượng biến	                 Ít	                  Nhiều hơn
# Độ ngắn gọn	                 Cao	              Trung bình
# Tiết kiệm bộ nhớ	             Tốt hơn	          Kém hơn
# Dễ debug	                     Khó hơn	          Dễ hơn
# Kiểm tra dữ liệu gốc           Không thuận tiện     Rất thuận tiện
# Phù hợp hệ thống bệnh viện	 Trung bình	          Tốt hơn

# chọn: Giải pháp 2 vì:

#   Dữ liệu y khoa yêu cầu độ chính xác cao
#   Cần dễ truy vết lỗi nhập liệu
#   Cần validate dữ liệu trước khi lưu
#   Dễ bảo trì hệ thống lâu dài

# code 

# ==========================================
# HỆ THỐNG CHUẨN HÓA SINH HIỆU BỆNH NHÂN
# ==========================================

print("==========================================")
print("   HỆ THỐNG TIẾP NHẬN CHỈ SỐ SINH HIỆU")
print("==========================================")

# Nhập dữ liệu ban đầu (str)
patient_code = input("Nhập mã bệnh nhân : ")

temperature_input = input("Nhập nhiệt độ cơ thể : ")
heart_rate_input = input("Nhập nhịp tim : ")

# Ép kiểu dữ liệu
temperature = float(temperature_input)

heart_rate = int(heart_rate_input)

print("KẾT QUẢ CHUẨN HÓA DỮ LIỆU ")

print("Mã bệnh nhân :", patient_code)
print("Nhiệt độ     :", temperature)
print("Nhịp tim     :", heart_rate)

print("Kiểu dữ liệu nhiệt độ :", type(temperature))
print("Kiểu dữ liệu nhịp tim :", type(heart_rate))

print("THÔNG BÁO DỮ LIỆU HỢP LỆ ")
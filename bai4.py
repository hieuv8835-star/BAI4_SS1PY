# =========================================
# HỆ THỐNG TIẾP NHẬN VÀ CHUẨN HÓA SINH HIỆU
# =========================================

print("========================================")
print(" TIẾP NHẬN VÀ CHUẨN HÓA SINH HIỆU ")
print("========================================")

# Nhập dữ liệu ban đầu (dạng chuỗi)
patient_id_input = input("Nhập mã bệnh nhân : ")
temperature_input = input("Nhập nhiệt độ cơ thể : ")
heart_rate_input = input("Nhập nhịp tim : ")

# Ép kiểu dữ liệu
temperature = float(temperature_input)
heart_rate = int(heart_rate_input)

# Hiển thị thông tin
print("\n========================================")
print(" THÔNG TIN SINH HIỆU BỆNH NHÂN ")
print("========================================")

print("Mã bệnh nhân :", patient_id_input)
print("Nhiệt độ :", temperature)
print("Nhịp tim :", heart_rate)

# Kiểm tra kiểu dữ liệu
print("\n--- KIỂM TRA KIỂU DỮ LIỆU ---")
print("Kiểu dữ liệu nhiệt độ :", type(temperature))
print("Kiểu dữ liệu nhịp tim :", type(heart_rate))

print("\n=> Chuẩn hóa dữ liệu thành công!")
print("========================================")
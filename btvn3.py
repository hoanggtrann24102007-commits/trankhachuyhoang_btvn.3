name = input("Nhập tên bệnh nhân: ")
age = int(input("Nhập tuổi: "))

if name.strip() == "":
    print("LỖI: Tên không được để trống!")
    exit()

if age < 0 or age > 150:
    print("LỖI: Tuổi không hợp lệ!")
    exit()

if age < 6:
    status = "Ưu tiên khám Nhi"

elif age >= 80:
    status = "Ưu tiên hỗ trợ người cao tuổi"

else:
    status = "Khám thông thường"

print("\n===== THÔNG TIN KHÁM =====")
print("Tên bệnh nhân:", name)
print("Tuổi:", age)
print("Kết quả phân luồng:", status)
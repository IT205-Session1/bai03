#Phân tích và thiết kế giải pháp
#Input
#Nhân viên lễ tân nhập:
#name_patient: Họ tên bệnh nhân -> str
#patient_id: Mã bệnh án -> str
#designated_clinic: Khoa/Phòng khám -> str
#Output
#Hiển thị Phiếu khám bệnh điện tử:
#Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]
#Giải pháp
#Dùng input() để nhập dữ liệu
#Lưu vào biến
#Dùng print() để hiển thị phiếu khám.


# BẮT ĐẦU
#     // Bước 1: Nhập liệu
#     NHẬP name_patient từ bàn phím
#     NHẬP patient_id từ bàn phím
#     NHẬP designated_clinic từ bàn phím
    
#     // Bước 2: Hiển thị kết quả
#     HIỂN THỊ chuỗi: "Bệnh nhân: " + name_patient + " - Mã BA: " + patient_id + " - Chuyển tới: " + designated_clinic
# KẾT THÚC

print("He thong tiep nhan benh an")
name_patient = input("Họ và tên bệnh nhân: ")
patient_id = input("Mã bệnh án : ")
designated_clinic = input("Phòng khám chỉ định: ")
print("Bệnh nhân: ", name_patient)
print("Mã Ba: ", patient_id)
print("Chuyển tới: ", designated_clinic)
print("Phieu kham benh: ")
print(f"Bệnh nhân: {name_patient} - mã BA: {patient_id} - chuyển tới {designated_clinic}")
"""
Lỗi logic: Tên biến được sử dụng sai trong phần output, \
           dẫn đến chương trình in ra thông tin không đúng với dữ liệu mong muốn.
 """
# Sửa code :
print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ')

name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bệnh: ')

print(' --- PHIẾU KHÁM BỆNH --- ')
print('Tên bệnh nhân:', name_patient)
print('Tuổi:', age)
print('Triệu chứng:', symptom)
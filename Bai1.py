# print(' --- HỆ THỐNG TIEP NHẬN BỆNH NHÂN --- ');
# name_patient = input ( 'Nhập tên bệnh nhân: ');
# age = int(input('Mời bạn nhập tuổi: '));
# symptom = input('Mời bạn nhập triệu chứng bênh: ');

# print(' -- PHIẾU KHÁM BỆNH --- ');
# print ('Tên bệnh nhân:', symptom);
# print('Tuổi:', name_patient);
# print ('Triệu chứng:', age);

# (1) Phân tích lỗi
# - Dò luồng thực thi : name_patient, age, symptom được nhập sai thứ tự
# - Chương trình k bị crash vì không lỗi cú pháp, các biền đều được khai báo 
# và python cho phép in nhiều kiểu dữ liệu bằng printf cũng như không 
# có phép toán sai kiểu dữ liệu nên ctrinh chạy bình thường
# - Nguyên nhân gây lỗi logic là do sử dụng sai biến khi in kết quả 
# (2) Sửa lỗi

print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ');
name_patient = input ( 'Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input('Mời bạn nhập triệu chứng bênh: ');

print(' -- PHIẾU KHÁM BỆNH --- ');
print ('Tên bệnh nhân:', name_patient);
print('Tuổi:', age);
print ('Triệu chứng:', symptom);
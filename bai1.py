# 2 dòng .strip và .title không làm thay đổi giá trị của bản gốc vì bản chất nó là trả về 1 biến mới đã được thay đổi 
# cần phải gán cái được sửa vào 1 biến 
# phương thức extend sẽ thêm từng giá trị của 1 cái list vào 1 cái list còn lại. vì string bản chất là một list gồm các chữ nên nó sẽ thêm vào từng chữ một
# để dữ liệu đúng, ta cần thay thế extend bằng append

# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]
# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Cố gắng chuẩn hóa tên bệnh
    diagnosis = raw_diagnosis.strip().title()
    # Thêm chẩn đoán vào danh sách bệnh án
    current_list.append(diagnosis)
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)

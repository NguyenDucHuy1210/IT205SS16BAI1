# Hai dòng lệnh raw_diagnosis.strip() và raw_diagnosis.title() không làm thay đổi giá trị của biến raw_diagnosis vì trong Python, String (chuỗi ký tự) là một kiểu dữ liệu bất biến (Immutable); các phương thức này chỉ xử lý và trả về một chuỗi kết quả hoàn toàn mới ở một vùng nhớ khác chứ không thể chỉnh sửa trực tiếp trên chuỗi gốc ban đầu.

# Để các hàm xử lý chuỗi ở trên thực sự phát huy tác dụng và lưu lại giá trị mới, chúng ta cần sử dụng cú pháp gán ngược lại kết quả vào chính biến đó (hoặc một biến mới) theo dạng: raw_diagnosis = raw_diagnosis.strip().title().

# Phương thức extend() của List hoạt động bằng cách lặp qua từng phần tử của một "iterable" (tập hợp) được truyền vào để thêm lần lượt vào cuối danh sách; do Python coi một chuỗi văn bản (String) là một tập hợp các ký tự, nên khi truyền chuỗi vào extend(), hàm sẽ rã chuỗi ra và thêm từng chữ cái, dấu cách như 'v', 'i', 'E', 'm' một cách rời rạc vào danh sách.

# Để khắc phục lỗi "vỡ vụn" chữ cái và đưa nguyên vẹn cả một chuỗi vào danh sách như một phần tử duy nhất, chúng ta cần thay thế phương thức extend() bằng phương thức append() của List.




# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]
# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Cố gắng chuẩn hóa tên bệnh
    raw_diagnosis = raw_diagnosis.strip().title()

    # Thêm chẩn đoán vào danh sách bệnh án
    current_list.append(raw_diagnosis)
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)
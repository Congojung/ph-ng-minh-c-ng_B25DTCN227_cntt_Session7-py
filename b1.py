# Phân tích lỗi:
# - Chuỗi trong Python là immutable (bất biến).
# - Các phương thức như .strip(), .title(), .upper(), .lower() không thay đổi trực tiếp chuỗi gốc,
#   mà trả về một chuỗi mới.
# - Nếu không gán lại kết quả thì dữ liệu ban đầu vẫn giữ nguyên → chương trình chạy nhưng hiển thị sai.

# Legacy code (sai vì không gán lại):
# student_name = "  nguYEn vAn a  "
# student_name.strip().title()
# print(student_name)   # vẫn in ra "  nguYEn vAn a  "

# Sửa lỗi: cần gán lại kết quả sau khi chuẩn hóa
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  student01@gmail.com  "

# Chuẩn hóa dữ liệu
student_name = student_name.strip().title()   # Xóa khoảng trắng, viết hoa chữ cái đầu
student_code = student_code.strip().upper()   # Xóa khoảng trắng, viết hoa toàn bộ
email = email.strip().lower()                 # Xóa khoảng trắng, viết thường toàn bộ

# In kết quả
print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)

# Kết quả đúng:
# Họ tên: Nguyen Van A
# Mã học viên: RK-001-PYTHON
# Email: student01@gmail.com

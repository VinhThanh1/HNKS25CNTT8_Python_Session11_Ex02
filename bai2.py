# (1) Phân tích lỗi
# - Key của employee: employee_id, full_name, department, status
# - employee[0] lỗi vì dictionary truy cập bằng key, không phải index
# - Lấy mã nhân viên: employee["employee_id"]
# - employee["name"] lỗi vì key đúng là "full_name"
# - employee["employee_status"] tạo key mới, cần dùng key "status"
# - Dictionary không có append()
# - Thêm lương: employee["base_salary"] = 15000000
# - del employee["team"] lỗi vì key đúng là "department"

# (2) Sửa lỗi

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy thông tin
employee_id = employee["employee_id"]
full_name = employee["full_name"]

# Cập nhật trạng thái
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary"] = 15000000

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)
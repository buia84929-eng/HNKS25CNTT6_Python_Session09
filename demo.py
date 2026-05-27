students = ['Anh','Diệp', 'Lê', 'Trung']

# ============= Thêm ==============
# Thêm vào cuối
students.append('Long')
# Thyêm vào vị trí
students.insert(0, 'Dũng')
# Nối dnah sach
students.extend(['1','2','3'])
students += ['4','5']

# ============= Sửa ==============
# Sửa phần tử trong danh sách
# Sửa sinh viên đầu tiên thành đạt
students[0] = 'Đạt'
# Sửa sinh viên cuối cùng thành 'Đạo'
students[-1] = 'Đạo'
# Sửa sinh viên tên Trung thành An
trung_index = students.index('Trung')
students[trung_index] = 'An'

# ============= Xóa ==============
# Xóa phần tử trong danh sách
# Xóa theo giá trị 
students.remove('1')
# Xóa theo chỉ mục
students.pop(6)
# Xóa 1 phần danh sách
del students[6:8]

print(students)
print(students[0])


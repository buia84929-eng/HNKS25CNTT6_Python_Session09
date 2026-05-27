# Phân tích lỗi
# Sau lệnh express_orders.insert(0, "GE100-FAST"), danh sách thay đổi thế nào? 
# Phần tử "GE100-FAST" được thêm vào vị trí index = 0. Toàn bộ các phần tử cũ bị đẩy lùi sang phải 1 vị trí

# Vì sao dòng sau sửa nhầm đơn hàng "GE101" thay vì sửa "GE102-WRONG"?
# vì khi thêm đơn hỏa tốc bên trên, các phần tử còn lại bị dịch sang phải 1 đơn  vị nên câu lệnh express_orders[1] = "GE102-UPDATED" sẽ sửa nhầm "GE101" thay vì "ge102"

# Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" nằm ở index nào?
# Nằm ở index 2.

# dòng express_orders.pop(3) không xóa đúng đơn hàng bị hủy vì index của đơn hàng bị hủy đã bị đẩy sang 4 nên pop(3) đã xóa nhầm

# Nếu muốn xóa đúng đơn hàng "GE103-CANCEL", nên dùng remove() thế nào?
# dùng lệnh: express_orders.remove("GE103-CANCEL")

# Phương thức pop() không truyền index sẽ lấy phần tử ở đâu trong danh sách?
# Lấy phần tử nằm ở cuối cùng của danh sách.

# Vì sao dòng current_order = express_orders.pop() lấy sai đơn hàng đang giao? 
# Vì pop() mặc định lấy đơn hàng ở cuối danh sách , trong khi đơn hàng yêu cầu "GE100-FAST" nằm đầu sanh sách

# Muốn lấy đơn hàng đầu tiên trong danh s/ách ra để giao, cần viết lệnh thế nào?
# Viết lệnh: current_order = express_orders.pop(0)

# Muốn chương trình cho ra kết quả đúng, cần sửa lại những dòng nào?
# Cần sửa lại 3 dòng cuối

# Danh sách đơn hàng
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng
express_orders.append("GE104")

#  Chèn đơn hàng 
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai 
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng 
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên  để giao
current_order = express_orders.pop(0)

# In kết quả kiểm tra đầu ra
print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)
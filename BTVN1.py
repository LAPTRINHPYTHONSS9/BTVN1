# 1. Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# 2. Thêm "GE004" vào cuối danh sách
delivery_orders.append("GE004")

# 3. Chèn "GE000" vào đầu danh sách (Lúc này: ['GE000', 'GE001', 'GE002', 'GE003-CANCEL', 'GE004'])
delivery_orders.insert(0, "GE000")

# 4. Sửa mã "GE002" thành "GE002-UPDATED" (GE002 đang ở index 2)
delivery_orders[2] = "GE002-UPDATED"

# 5. Xoá mã “GE003-CANCEL” bằng giá trị
delivery_orders.remove("GE003-CANCEL")

# 6. Lấy đơn hàng cuối cùng ("GE004") ra và lưu vào biến transferred_order
transferred_order = delivery_orders.pop()

# In kết quả kiểm tra
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)
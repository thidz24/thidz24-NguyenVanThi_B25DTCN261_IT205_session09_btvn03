order_list = ["GE001", "GE002", "GE003"]

while True:
    choice = int(input("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
Nhập chức năng (1-4): """))
    match choice:
        case 1:
            if order_list == []:
                print("Danh sách đơn hàng hiện đang trống.")
            print("Danh sách đơn hàng hiện tại:")
            for index in range(len(order_list)):
                print(f"{index + 1}. {order_list[index]}")
        case 2:
            order_id = input("Nhập mã đơn hàng: ").strip().upper()
            order_list.append(order_id)
        case 3:
            index_delete = int(input("Nhập vị trí cần xóa bắt đầu từ 1: "))
            if index_delete < 0 or index_delete > len(order_list):
                print("Vị trí cần xóa không hợp lệ")
            order_list.pop(index_delete - 1)
        case 4:
            print("Thoát chương trình.")
            break
        case _:
            print("Lỗi! Vui lòng nhập lại (1-4)")
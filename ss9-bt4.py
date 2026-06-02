# append() dùng để thêm đơn hàng mới vào cuối danh sách
# vị trí người dùng nhập bắt đầu từ 1 nên cần trừ đi 1 để đổi sang index Python
# strip() dùng để xóa khoảng trắng ở đầu và cuối chuỗi
# upper() dùng để chuyển dữ liệu thành chữ in hoa
# pop(index) dùng để xóa phần tử tại vị trí chỉ định và trả về phần tử vừa xóa
# split(" - ") dùng để tách mã đơn hàng và trạng thái đơn hàng
# enumerate() dùng để đánh số thứ tự khi hiển thị danh sách

order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

is_running = True

while is_running:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    choice = int(input("Nhập lựa chọn: "))

    if choice == 1:
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")

    elif choice == 2:
        is_update = True

        while is_update:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")

            sub_choice = int(input("Nhập lựa chọn: "))

            if sub_choice == 1:
                order_code = input("Nhập mã đơn hàng: ").strip().upper()
                status = input("Nhập trạng thái: ").strip().upper()

                new_order = order_code + " - " + status

                order_list.append(new_order)

                print("Thêm đơn hàng thành công!")

            elif sub_choice == 2:
                position = int(input("Nhập vị trí cần sửa: "))

                index = position - 1

                if 0 <= index < len(order_list):
                    order_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                    status = input("Nhập trạng thái mới: ").strip().upper()

                    order_list[index] = order_code + " - " + status

                    print("Cập nhật đơn hàng thành công!")
                else:
                    print("Không tồn tại đơn hàng ở vị trí này!")

            elif sub_choice == 3:
                position = int(input("Nhập vị trí cần xóa: "))

                index = position - 1

                if 0 <= index < len(order_list):
                    removed_order = order_list.pop(index)

                    print("Đơn hàng vừa xóa:", removed_order)
                else:
                    print("Không tồn tại đơn hàng ở vị trí này!")

            elif sub_choice == 4:
                is_update = False

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

    elif choice == 3:
        pending_count = 0
        delivering_count = 0
        completed_count = 0
        cancelled_count = 0

        for order in order_list:
            status = order.split(" - ")[1]

            if status == "PENDING":
                pending_count += 1

            elif status == "DELIVERING":
                delivering_count += 1

            elif status == "COMPLETED":
                completed_count += 1

            elif status == "CANCELLED":
                cancelled_count += 1

        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print("PENDING:", pending_count)
        print("DELIVERING:", delivering_count)
        print("COMPLETED:", completed_count)
        print("CANCELLED:", cancelled_count)
        print("Tổng số đơn hàng:", len(order_list))

    elif choice == 4:
        print("Thoát chương trình")
        is_running = False

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
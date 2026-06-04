# PHÂN TÍCH INPUT/OUTPUT:
# - Input: Kiểu Chuỗi (Lựa chọn menu, Mã SP, Tên SP) 
#          Kiểu Số nguyên (Số lượng, Đơn giá - cần dùng isdigit() để kiểm tra).
# - Output: Bảng danh sách giỏ hàng (căn lề, định dạng tiền tệ) 
#           Các thông báo trạng thái (thành công, thất bại, không hợp lệ).
#
# KỸ THUẬT & GIẢI PHÁP CỐT LÕI:
# - Cấu trúc dữ liệu: Danh sách chứa các Từ điển (List of Dictionaries).
# - Điều hướng: Vòng lặp `while True` kết hợp cấu trúc `match...case`.
# - Validation: Dùng vòng lặp while cục bộ để bắt buộc nhập đúng định dạng số.
# - Tìm kiếm & Cập nhật: Dùng vòng lặp for kết hợp biến trạng thái (flag = True/False) 
#   để xác định sản phẩm đã tồn tại trong giỏ hay chưa.
#
# LUỒNG THUẬT TOÁN (MÃ GIẢ RÚT GỌN):
# - Bước 1: Hiển thị Menu (1 đến 5).
# - Bước 2: Xử lý lựa chọn:
#   + [1] Xem: Duyệt danh sách, in bảng chi tiết, cộng dồn tổng tiền và tổng số lượng.
#   + [2] Thêm: Nhập mã SP. Nếu đã có -> cộng dồn số lượng. Nếu chưa có -> tạo mới.
#   + [3] Sửa: Nhập mã SP. Nếu tìm thấy -> ghi đè số lượng mới. Nếu không -> báo lỗi.
#   + [4] Xóa: Nhập mã SP. Nếu tìm thấy -> xóa khỏi danh sách. Nếu không -> báo lỗi.
#   + [5] Thoát: Kết thúc chương trình (break).
# - Bước 3: Lặp lại Menu cho đến khi người dùng chọn thoát.


cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]
while True:
    print("="*50)
    print("           SHOPEE CART MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("="*50)
    choice = input("Mời bạn chọn chức năng (1-5): ")
    match choice:
        case "1":
            total_price = 0
            total_product = 0
            print("--- CHI TIẾT SẢN PHẨM ---")
            print(f"{"STT":<5} | {"Mã SP":<5} | {"Tên Sản Phẩm":<22} | {"SL":<2} | {"Đơn Giá":<15} | {"Thành Tiền"}")
            print("---------------------------------------------------------------------------")
            for index,value in enumerate (cart_items,start=1):
                print(f"{index:<5} | {value['id']:<5} | {value['name']:<22} | {value['number']:<2} | {f"{value['price']:,}đ":<15} | {value['number']*value['price']:,}đ")
                print("---------------------------------------------------------------------------")
                total_price += value["number"]*value["price"] 
                total_product += value["number"]
            print(f"=> Tổng số lượng sản phẩm trong giỏ: {total_product}")
            print(f"=>TỔNG TIỀN THANH TOÁN {total_price:,}đ")
            print()
        case "2":
            product_id = input("Mã sản phẩm mới: ")
            product_name = input("Tên sản phẩm mới: ")
            while True:
                product_quantity = input("Nhập số lượng: ")
                if (product_quantity.isdigit()):
                    product_quantity = int(product_quantity)
                    break
                else:
                    print("Không hợp lệ")
            while True:        
                product_price = input("Nhập đơn giá: ")
                if (product_price.isdigit()):
                    product_price = int(product_price)
                    break
                else:
                    print("Không hợp lệ")
            flag = False
            for index,value in enumerate(cart_items,start=0):
                if product_id == value["id"]:
                    value["number"] += product_quantity
                    flag = True
                    break
            if (flag == False):
                cart_items.append({"id":product_id,"name":product_name,"number":product_quantity,"price":product_price})
        case "3":
            new_product_id = input("Mã sản phẩm: ")
            while True:
                new_product_quantity = input("Nhập số lượng: ")
                if (new_product_quantity.isdigit()):
                    new_product_quantity = int(new_product_quantity)
                    break
                else:
                    print("Không hợp lệ")
            flag = False
            for index,value in enumerate(cart_items,start=0):
                if new_product_id == value["id"]:
                    print("Đã cập nhật")
                    value["number"] = new_product_quantity
                    flag = True
                    break
            if (flag == False):
                print("Không tìm thấy sản phẩm")
        case "4":
            delete_product_id = input("Mã sản phẩm cần xóa: ")
            flag = False
            for index,value in enumerate(cart_items,start=0):
                if delete_product_id == value["id"]:
                    print("Đã xóa")
                    cart_items.pop(index)
                    flag = True
                    break
            if (flag == False):
                print("Không tìm thấy sản phẩm")
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")
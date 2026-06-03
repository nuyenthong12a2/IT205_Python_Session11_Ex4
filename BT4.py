# I. Phân Tích Và Thiết Kế Giải Pháp1. Phân tích Input / OutputChức năngInput (Kiểu dữ liệu)Output (Kiểu dữ liệu / Hiển thị)1. Xem kho & Cảnh báoKhông có.Chuỗi văn bản phân loại trạng thái: "Hết hàng", "Sắp hết hàng", "Còn hàng".2. Bán sản phẩm- product_id (String)- buy_quantity (String -> Int)- Trừ quantity, tăng sold.- In số tiền khách phải trả.- Báo lỗi nếu vượt tồn kho hoặc sai mã.3. Nhập thêm hàng- product_id (String)- add_quantity (String -> Int)- Cộng dồn vào quantity.4. Báo cáo doanh thuKhông có.Thống kê tổng tiền, chi tiết từng sản phẩm và thuật toán tìm sản phẩm có thuộc tính sold lớn nhất (Max).5. ThoátKhông có.In thông báo kết thúc ca làm việc và ngắt vòng lặp.2. Đề xuất giải pháp & Xử lý Edge CasesCảnh báo tồn kho (Chức năng 1): Dùng cấu trúc rẽ nhánh lồng logic:if quantity == 0: Hết hàngelif quantity <= 5: Sắp hết hàngelse: Còn hàngChuẩn hóa chuỗi & Kiểm tra tồn tại (Bẫy 1, 2): Tiếp tục dùng .strip().upper() để xử lý ID. Duyệt for để tìm kiếm đối tượng dictionary mục tiêu.Xử lý số lượng hợp lệ (Bẫy 3): Dùng .isdigit() để chặn ký tự lạ và số âm. Ép kiểu sang số nguyên và kiểm tra điều kiện > 0.Kiểm tra số lượng bán tối đa (Bẫy 4): So sánh điều kiện if buy_quantity > target_product["quantity"]. Nếu thỏa mãn, chặn giao dịch và báo lỗi "Số lượng trong kho không đủ để bán".Thuật toán Tìm Sản Phẩm Bán Chạy Nhất (Chức năng 4):Khởi tạo biến max_sold = 0 và best_seller = None.Duyệt qua danh sách, nếu product["sold"] > max_sold, cập nhật lại max_sold và gán best_seller = product["product_name"].Đồng thời, dùng biến tích lũy total_revenue += revenue để tính tổng doanh thu toàn cửa hàng.


product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]


while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    # --- CHỨC NĂNG 1: HIỂN THỊ DANH SÁCH & CẢNH BÁO TỒN KHO ---
    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, product in enumerate(product_list, start=1):
                # Phân loại trạng thái hàng tồn kho theo quy định
                qty = product["quantity"]
                if qty == 0:
                    status = "Hết hàng"
                elif qty <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                
                print(f"{index}. Mã SP: {product['product_id']} | "
                      f"Tên: {product['product_name']} | "
                      f"Giá: {product['price']} | "
                      f"Tồn kho: {qty} | "
                      f"Đã bán: {product['sold']} | "
                      f"Trạng thái: {status}")
                      
    # --- CHỨC NĂNG 2: BÁN SẢN PHẨM CHO KHÁCH HÀNG ---
    elif choice == "2":
        input_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        
        # Kiểm tra sản phẩm tồn tại (Bẫy 2)
        target_product = None
        for product in product_list:
            if product["product_id"] == input_id:
                target_product = product
                break
                
        if target_product is None:
            print("Không tìm thấy sản phẩm cần bán")
            continue
            
        raw_quantity = input("Nhập số lượng khách mua: ").strip()
        
        # Kiểm tra tính hợp lệ số lượng số nguyên dương (Bẫy 3)
        if not raw_quantity.isdigit():
            print("Số lượng mua không hợp lệ")
            continue
            
        buy_quantity = int(raw_quantity)
        if buy_quantity <= 0:
            print("Số lượng mua không hợp lệ")
            continue
            
        # Kiểm tra bẫy số lượng vượt quá tồn kho (Bẫy 4)
        if buy_quantity > target_product["quantity"]:
            print("Số lượng trong kho không đủ để bán")
            continue
            
        # Tiến hành cập nhật dữ liệu khi tất cả điều kiện thỏa mãn
        target_product["quantity"] -= buy_quantity
        target_product["sold"] += buy_quantity
        total_pay = target_product["price"] * buy_quantity
        
        print(f"Bán hàng thành công! Số tiền khách cần thanh toán: {total_pay} VND")
        
    # --- CHỨC NĂNG 3: NHẬP THÊM HÀNG VÀO KHO ---
    elif choice == "3":
        input_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        
        # Tìm kiếm sản phẩm tồn tại trong danh sách (Bẫy 2)
        target_product = None
        for product in product_list:
            if product["product_id"] == input_id:
                target_product = product
                break
                
        if target_product is None:
            print("Không tìm thấy sản phẩm cần nhập kho")
            continue
            
        raw_quantity = input("Nhập số lượng nhập thêm: ").strip()
        
        # Kiểm tra số lượng nhập hợp lệ (Bẫy 3)
        if not raw_quantity.isdigit():
            print("Số lượng nhập kho không hợp lệ")
            continue
            
        add_quantity = int(raw_quantity)
        if add_quantity <= 0:
            print("Số lượng nhập kho không hợp lệ")
            continue
            
        # Tiến hành cộng dồn kho hàng
        target_product["quantity"] += add_quantity
        print(f"Nhập kho thành công! Tồn kho hiện tại của {target_product['product_name']}: {target_product['quantity']}")
        
    # --- CHỨC NĂNG 4: XEM BÁO CÁO DOANH THU ---
    elif choice == "4":
        total_revenue = 0
        max_sold = 0
        best_seller = ""
        
        # Kiểm tra xem tổng số lượng đã bán của toàn cửa hàng có bằng 0 không
        all_sold_zero = True
        for product in product_list:
            if product["sold"] > 0:
                all_sold_zero = False
                break
                
        if all_sold_zero or not product_list:
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            print("Chưa có doanh thu phát sinh.")
        else:
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            for index, product in enumerate(product_list, start=1):
               
                revenue = product["price"] * product["sold"]
                total_revenue += revenue
                
                print(f"{index}. {product['product_name']} | "
                      f"Đã bán: {product['sold']} | "
                      f"Doanh thu: {revenue}")
                
               
                if product["sold"] > max_sold:
                    max_sold = product["sold"]
                    best_seller = product["product_name"]
            
            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller}")
            

    elif choice == "5":
        print("Thoát chương trình.")
        break
        
   
    else:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

# MENU CHÍNH

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho")
    print("6. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    # CHỨC NĂNG 1: HIỂN THỊ
    if choice == "1":

        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")

            i = 1
            for p in product_list:

                if p["quantity"] == 0:
                    status = "Hết hàng"
                elif p["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{i}. Mã SP: {p['product_id']} | "
                    f"Tên: {p['product_name']} | "
                    f"Giá: {p['price']} | "
                    f"Tồn kho: {p['quantity']} | "
                    f"Đã bán: {p['sold']} | "
                    f"Đổi trả: {p['returned']} | "
                    f"Giảm giá: {p['discount']}% | "
                    f"Trạng thái: {status}"
                )
                i += 1

    # CHỨC NĂNG 2: BÁN HÀNG
    elif choice == "2":

        product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()

        product = None
        for p in product_list:
            if p["product_id"] == product_id:
                product = p
                break

        if product is None:
            print("Không tìm thấy sản phẩm cần bán")
        else:
            try:
                qty = int(input("Nhập số lượng khách mua: ").strip())

                if qty <= 0:
                    print("Số lượng mua không hợp lệ")

                elif qty > product["quantity"]:
                    print("Số lượng trong kho không đủ để bán")

                else:
                    price_after_discount = product["price"] * (100 - product["discount"]) / 100
                    total = price_after_discount * qty

                    product["quantity"] -= qty
                    product["sold"] += qty

                    print("Bán hàng thành công")
                    print("Tổng tiền:", int(total))

            except ValueError:
                print("Số lượng mua không hợp lệ")

    # CHỨC NĂNG 3: ĐỔI TRẢ
    elif choice == "3":

        product_id = input("Nhập mã sản phẩm muốn đổi/trả: ").strip().upper()

        product = None
        for p in product_list:
            if p["product_id"] == product_id:
                product = p
                break

        if product is None:
            print("Không tìm thấy sản phẩm cần đổi trả")

        else:
            try:
                qty = int(input("Nhập số lượng đổi/trả: ").strip())

                if qty <= 0:
                    print("Số lượng đổi/trả không hợp lệ")

                elif qty > product["sold"]:
                    print("Số lượng đổi/trả không được vượt quá số lượng đã bán")

                else:
                    price_after_discount = product["price"] * (100 - product["discount"]) / 100
                    refund = price_after_discount * qty

                    product["sold"] -= qty
                    product["quantity"] += qty
                    product["returned"] += qty

                    print("Xử lý đổi trả thành công")
                    print("Tiền hoàn lại:", int(refund))

            except ValueError:
                print("Số lượng đổi/trả không hợp lệ")

    # CHỨC NĂNG 4: GIẢM GIÁ
    elif choice == "4":

        product_id = input("Nhập mã sản phẩm cần giảm giá: ").strip().upper()

        product = None
        for p in product_list:
            if p["product_id"] == product_id:
                product = p
                break

        if product is None:
            print("Không tìm thấy sản phẩm")

        else:
            try:
                discount = int(input("Nhập phần trăm giảm giá: ").strip())

                if discount < 0 or discount > 70:
                    print("Phần trăm giảm giá không hợp lệ")
                else:
                    product["discount"] = discount
                    print("Áp dụng giảm giá thành công")

            except ValueError:
                print("Phần trăm giảm giá không hợp lệ")

    # CHỨC NĂNG 5: NHẬP KHO
    elif choice == "5":

        product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

        product = None
        for p in product_list:
            if p["product_id"] == product_id:
                product = p
                break

        if product is None:
            print("Không tìm thấy sản phẩm")

        else:
            try:
                qty = int(input("Nhập số lượng nhập thêm: ").strip())

                if qty <= 0:
                    print("Số lượng nhập kho không hợp lệ")
                else:
                    product["quantity"] += qty
                    print("Nhập kho thành công")

            except ValueError:
                print("Số lượng nhập kho không hợp lệ")

    # CHỨC NĂNG 6: THOÁT
    elif choice == "6":
        print("Thoát chương trình.")
        break

    # LỖI MENU
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
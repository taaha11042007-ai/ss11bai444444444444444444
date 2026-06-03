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

def tim_san_pham_theo_ma(ma_sp):
    ma_chuan_hoa = ma_sp.strip().upper()
    for product in product_list:
        if product["product_id"] == ma_chuan_hoa:
            return product
    return None

def chay_chuong_trinh():
    while True:
        print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
        print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
        print("2. Bán sản phẩm cho khách hàng")
        print("3. Nhập thêm hàng vào kho")
        print("4. Xem báo cáo doanh thu")
        print("5. Thoát chương trình")
        print("===========================================")
        
        try:
            lua_chon = int(input("Mời bạn chọn chức năng (1-5): "))
            if lua_chon < 1 or lua_chon > 5:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                continue
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            continue

        if lua_chon == 1:
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")
                for idx, prod in enumerate(product_list, start=1):
                    if prod["quantity"] == 0:
                        trang_thai = "Hết hàng"
                    elif prod["quantity"] <= 5:
                        trang_thai = "Sắp hết hàng"
                    else:
                        trang_thai = "Còn hàng"
                        
                    print(f"{idx}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | "
                          f"Giá: {prod['price']} | Tồn kho: {prod['quantity']} | "
                          f"Đã bán: {prod['sold']} | Trạng thái: {trang_thai}")

        elif lua_chon == 2:
            print("\n--- BÁN SẢN PHẨM KHÁCH HÀNG ---")
            ma_nhap = input("Nhập mã sản phẩm khách muốn mua: ")
            prod = tim_san_pham_theo_ma(ma_nhap)
            
            if prod is None:
                print("Không tìm thấy sản phẩm cần bán")
                continue
                
            try:
                so_luong_mua = int(input("Nhập số lượng khách mua: "))
                if so_luong_mua <= 0:
                    print("Số lượng mua không hợp lệ")
                    continue
            except ValueError:
                print("Số lượng mua không hợp lệ")
                continue
                
            if so_luong_mua > prod["quantity"]:
                print("Số lượng trong kho không đủ để bán")
                continue
                
            prod["quantity"] -= so_luong_mua
            prod["sold"] += so_luong_mua
            thanh_tien = so_luong_mua * prod["price"]
            print(f"Bán hàng thành công! Tổng số tiền khách cần thanh toán: {thanh_tien} VNĐ")

        elif lua_chon == 3:
            print("\n--- NHẬP THÊM HÀNG VÀO KHO ---")
            ma_nhap = input("Nhập mã sản phẩm cần nhập thêm: ")
            prod = tim_san_pham_theo_ma(ma_nhap)
            
            if prod is None:
                print("Không tìm thấy sản phẩm cần nhập kho")
                continue
                
            try:
                so_luong_nhap = int(input("Nhập số lượng nhập thêm: "))
                if so_luong_nhap <= 0:
                    print("Số lượng nhập kho không hợp lệ")
                    continue
            except ValueError:
                print("Số lượng nhập kho không hợp lệ")
                continue
                
            prod["quantity"] += so_luong_nhap
            print(f"Nhập kho thành công! Số lượng tồn kho mới của {prod['product_id']} là: {prod['quantity']}")

        elif lua_chon == 4:
            tong_da_ban = sum(prod["sold"] for prod in product_list)
            if tong_da_ban == 0:
                print("\nChưa có doanh thu phát sinh.")
                continue
                
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            tong_doanh_thu = 0
            sp_ban_chay_nhat = product_list[0]
            
            for idx, prod in enumerate(product_list, start=1):
                doanh_thu_sp = prod["price"] * prod["sold"]
                tong_doanh_thu += doanh_thu_sp
                
                if prod["sold"] > sp_ban_chay_nhat["sold"]:
                    sp_ban_chay_nhat = prod
                    
                print(f"{idx}. {prod['product_name']} | Đã bán: {prod['sold']} | Doanh thu: {doanh_thu_sp}")
                
            print("-------------------------------------------")
            print(f"Tổng doanh thu: {tong_doanh_thu}")
            print(f"Sản phẩm bán chạy nhất: {sp_ban_chay_nhat['product_name']}")

        elif lua_chon == 5:
            print("Thoát chương trình.")
            break

if __name__ == "__main__":
    chay_chuong_trinh()
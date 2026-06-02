cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n=================================")
    print("SHOPEE CART MANAGEMENT SYSTEM")
    print("=================================")
    print("1. Xem chi tiet gio hang & Tinh tong tien")
    print("2. Them san pham moi / Cong don so luong")
    print("3. Cap nhat so luong cua mot san pham")
    print("4. Xoa san pham khoi gio hang")
    print("5. Thoat chuong trinh")
    print("=================================")

    choice = input("Moi ban chon chuc nang (1-5): ")

    if choice not in ["1", "2", "3", "4", "5"]:
        print("Lua chon khong hop le!")
        continue

    match choice:

        case "1":
            total_quantity = 0
            total_price = 0

            print("\n----- CHI TIET GIO HANG -----")
            print("STT | Ma SP | Ten San Pham | SL | Don Gia | Thanh Tien")

            for index, item in enumerate(cart_items, start=1):
                item_total = item[2] * item[3]

                print(
                    f"{index} | {item[0]} | {item[1]} | {item[2]} | {item[3]:,} | {item_total:,}"
                )

                total_quantity += item[2]
                total_price += item_total

            print("---------------------------------")
            print("Tong so luong san pham:", total_quantity)
            print("Tong tien:", f"{total_price:,} đ")

        case "2":
            product_id = input("Nhap ma san pham: ").upper()
            product_name = input("Nhap ten san pham: ")
            quantity = int(input("Nhap so luong: "))
            unit_price = int(input("Nhap don gia: "))

            flag = False

            for item in cart_items:
                if item[0] == product_id:
                    item[2] += quantity
                    found = True
                    print("Da cong don so luong!")
                    break

            if not flag:
                cart_items.append(
                    [product_id, product_name, quantity, unit_price]
                )
                print("Them san pham moi thanh cong!")

        case "3":
            product_id = input("Nhap ma san pham can cap nhat: ").upper()

            found = False

            for item in cart_items:
                if item[0] == product_id:
                    new_quantity = int(input("Nhap so luong moi: "))
                    item[2] = new_quantity
                    found = True
                    print("Cap nhat thanh cong!")
                    break

            if not found:
                print("Khong tim thay san pham!")

        case "4":
            product_id = input("Nhap ma san pham can xoa: ").upper()

            found = False

            for item in cart_items:
                if item[0] == product_id:
                    cart_items.remove(item)
                    found = True
                    print("Xoa thanh cong!")
                    break

            if not found:
                print("Khong tim thay san pham!")

        case "5":
            print("Cam on ban da su dung chuong trinh!")
            break
        case "_":
            print("Lua chon khong hop le")
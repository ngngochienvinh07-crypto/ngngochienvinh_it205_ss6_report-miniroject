qty_laptop = 0
qty_phone = 0
qty_tablet = 0
while True:
    print("""1. Xem bao cao ton kho
    2. Nhập kho
    3. Xuất kho
    4. Cảnh bao hàng ton kho thấp
    5. Thoát chương trình.""")
    choice = int(input('Nhập lựa chọn: '))
    match choice:
        case 1:
            print(f'Laptop: {qty_laptop}')
            print(f'Phone: {qty_phone}')
            print(f'Table[: {qty_tablet}')
            
        case 2:
            while True:
                print('1-Laptop\n2-Phone\n3-Tablet')
                product_choice = int(input( 'Chọn sản phẩm nhập: '))
                if(product_choice != 1 and product_choice != 2 and product_choice != 3):
                    print( 'Sản phẩm không hợp lệ')
                    continue
                quantity = int(input( 'Nhập số lượng sản phẩm: '))
                if(product_choice == 1):
                   qty_laptop += quantity
                elif(product_choice == 2):
                   qty_phone += quantity
                else:
                  qty_tablet += quantity

        case 3:
            print("\n --- Xuất kho ---")
            print("1.Laptop")
            print("2.Phone")
            print("3.Tablet")
            product = int(input("Nhập sản phẩm bạn muốn nhập:"))

            while True:

                quantity = int(input("Nhập số lượng xuất: "))

                if quantity < 0:
                    print("Số lượng ko hợp lệ")
                    continue
                if product == 1:
                    if quantity > qty_laptop:
                        print("Số lượng ko hợp lệ")
                    else:
                        qty_laptop -= quantity
                elif product == 2:
                    if quantity > qty_phone:
                        print("Số lượng ko hợp lệ")
                    else:
                        qty_phone -= quantity
                elif product == 3:
                    if quantity > qty_tablet:
                        print("Số lượng ko hợp lệ")
                    else:
                        qty_tablet -= quantity
                else:
                    print("Lựa chọn ko hợp lệ")
                break

        case 4:
            print("\n --- Cảnh báo tồn kho thấp ---")

            if qty_laptop < 10:
                print(f"[Cảnh báo] mặt hàng Laptop tồn kho {qty_laptop} sắp hết.Còn {10-qty_laptop} nữa" )
            if qty_phone < 10:
                print(f"[Cảnh báo] mặt hàng Phone tồn kho {qty_phone} sắp hết.Còn {10-qty_phone} nữa" )
            if qty_tablet < 10:
                print(f"[Cảnh báo] mặt hàng Tablet tồn kho {qty_tablet} sắp hết.Còn {10-qty_tablet} nữa" )
            else:
                print("Tất cả mặt hàng đều còn")

        case 5:
            print('Thoát chương trình')
            break

        case _:
          print( 'Thông tin không hợp lệ')
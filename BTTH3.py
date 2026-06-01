while True:
    print(" --- HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE --- ")
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê  ")        
    print("2. Chuẩn hóa mã đơn hàng ")                                 
    print("3. Ẩn số điện thoại khách hàng " )                          
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng ")  
    print("5. Thoát chương trình")   

    choice = input("Mời bạn chọn chức năng: ")
    match int(choice):
        case "1":
            sender_name = input("Tên người gửi: ").strip().title()
            sender_phone = input("SĐT người gửi: ").strip()
            pickup_address = " ".join(input("Địa chỉ lấy hàng: ").split())
            receiver_name = input("Tên người nhận: ").strip().title()
            receiver_phone = input("SĐT người nhận: ").strip()
            delivery_address = " ".join(input("Địa chỉ giao hàng: ").split())
            note = input("Ghi chú giao hàng: ").strip()

            if note == "":
                print("Ghi chú giao hàng không được bỏ trống")
            else:
                print("\n--- Báo cáo ---")
                print("Tên người gửi:", sender_name)
                print("Tên người nhận:", receiver_name)
                print("Địa chỉ lấy hàng:", pickup_address)
                print("Địa chỉ giao hàng:", delivery_address)
                print("Ghi chú:", note)
                print("Độ dài ghi chú:", len(note))
                print("Số lượng từ:", len(note.split()))
                print("Ghi chú chữ thường:", note.lower())
                print("Ghi chú chữ hoa:", note.upper())

        case "2":
            order_code = input("Nhập mã đơn hàng: ").strip().upper().replace(" ", "-")
            if (not order_code.startswith("GRAB-")):
                order_code = "GRAB-" + order_code
            print("Mã đơn hàng chuẩn hóa:", order_code)

        case "3":
            if(len(sender_phone) == 0 or len(receiver_phone) == 0):
                print("Số điện thoại không hợp lệ: Số điện thoại không được trống!")
            elif(not phone.isdigit()):
                print("Số điện thoại không hợp lệ: Số điện thoại phải là chữ số!")
            elif(len(phone) != 10):
                print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
            else:
                masked = phone[:3] + "*****" + phone[-2:]
                if phone == sender_phone:
                    print("SĐT người gửi:", masked)
                else:
                    print("SĐT người nhận:", masked)

        case "4":
            find_word = input("Từ khóa cần tìm: ")
            replace_word = input("Từ khóa thay thế: ")

            count = note.count(find_word)
            if count == 0:
                print("Không tìm thấy từ khóa trong ghi chú")
            else:
                new_note = note.replace(find_word, replace_word)
                print(f"Số lần xuất hiện: {count}")
                print(f"Ghi chú sau khi thay thế: {new_note}")

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ!")
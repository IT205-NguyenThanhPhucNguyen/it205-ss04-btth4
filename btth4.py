      
lucky_number = 79
CHANCE = 5
for i in range(1, CHANCE + 1):
    guest_num = int(input(f"Lượt đoán {i} - Nhập số của bạn: "))

    if i == CHANCE:
        print("Thông báo: Bạn đã hết lượt chơi!")
        break
    elif guest_num < lucky_number:
        print("Gợi ý: Số của bạn nhỏ hơn mã số may mắn!")
    elif guest_num > lucky_number:
        print("Gợi ý: Số của bạn lớn hơn mã số may mắn!")
    else: 
        print("Chúc mừng. Bạn đã đoán chính xác mã số may mắn!")
        break

print("--- TRÒ CHƠI KẾT THÚC ---")

    
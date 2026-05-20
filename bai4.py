is_check = True
count_turned = 0
lucky_number = 5
while is_check : 
    print(f"Lượt đoán {count_turned + 1}")
    user_turn = int(input("Nhập số của bạn: "))
    if user_turn < lucky_number: 
        print("Số của bạn nhỏ hơn mã số may mắn!!!")
        count_turned += 1
    elif user_turn > lucky_number :
        print("Số của bạn lớn hơn số may mắn!!!")
        count_turned+= 1
    else : 
        print("Chức mừng bạn ! Bạn đã đoán chính xác số may mắn")
        is_check = False
        
    if count_turned== 5 :
        print("Kết thúc chương trình !!! ")
        is_check = False

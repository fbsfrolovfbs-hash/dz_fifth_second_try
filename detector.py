def detector(list):
    new_list = []
    for i in range(len(list)):
        if i != 0 and i != len(list) - 1:
            if list[i] > list[i - 1] and list[i] > list[i + 1]:
                new_list.append(list[i])
    return new_list

list = []
while True:
    user_number = input("Enter a number(1 - start, 2 - show max attemp, 3 - exit): ")
    if user_number.isdigit() and user_number == "1":
        list_number = input("Enter a number of detector): ")
        if list_number.isdigit():
            list.append(int(list_number))
    elif user_number.isdigit() and user_number == "2":
        print(detector(list))
    elif user_number.isdigit() and user_number == "3":
        exit()
    else:
        print("Invalid input")

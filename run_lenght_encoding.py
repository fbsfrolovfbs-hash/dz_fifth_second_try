def run(name):
    count = 1
    for i in range(0, len(name)):
        if i != len(name) - 1:
            if name[i] != name[i + 1]:
                print(f"{name[i]}{count}", end="")
                count = 1
            else:
                count += 1
        else:
            if name[i] == name[i - 1]:
                print(f"{name[i]}{count}", end="")
                count += 1
            else:
                print(f"{name[i]}{count}", end="")


while True:
    name = input("\nPlease enter your words: ")
    if name.isalpha():
        run(name)
    else:
        print("Please enter a valid word")
        break

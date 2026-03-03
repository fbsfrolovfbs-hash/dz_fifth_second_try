def run(letter):
    bed_list = ["bad","superbad"] #........
    spisok = letter.split(" ")
    count = 0
    for word in spisok:
        if word in bed_list or word.isupper():
            count += 1
        if count == 3:
            return False
    return True

while True:
    letter = input("\nPlease enter your letter: ")
    if letter:
        if run(letter):
            print("\nYou have successfully entered your letter")
        else:
            print("\nPlease enter a valid letter")
    else:
        print("Please enter a valid word")
        break

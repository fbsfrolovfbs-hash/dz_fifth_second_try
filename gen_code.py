import random


def run(letter, target):
    count = 0
    while letter != target:
        if len(letter) != len(target):
            print("Please enter a valid letter")
            return False
        else:
            for i in range(0, len(letter)):
                if letter[i] != target[i]:
                    parts = list(letter)
                    parts[i] = chr(random.randint(65, 90))
                    letter = "".join(parts)
                    count += 1
                    i -= 1
    if count == 0:
        return True
    else:
        print(f"{count} we need try")
        return False


while True:
    letter = input("\nPlease enter your letter: ")
    if letter:
        if run(letter,"PYTHON"):
            print(f"{letter} is correct")
        else:
            print(f"Your {letter}  was not correct")
    else:
        print("Please enter a valid word")
        break

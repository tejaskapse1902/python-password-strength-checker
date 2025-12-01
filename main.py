import string

def check_password_strength(password):

    strength_score = 0

    print("\n=== Necessary Suggestions ===")
    if(len(password) >= 8):
        strength_score += 1
    else:
        print("-Make a longer password.")

    if any(char.isdigit() for char in password):
        strength_score += 1
    else:
        print("-Add some digits in password.")

    if any(char.isupper() for char in password) and any(char.islower() for char in password):
        strength_score += 1
    else:
        print("-Add uppercase and lowercase characters both.")

    if any(char in string.punctuation for char in password):
        strength_score += 1
    else:
        print("-Add special charecters in password")

    if strength_score == 4:
        print("-Your password has all Necessary Suggestions!")

    return strength_score


print(" ==== Password Strength Checker ==== \n")

password = input("Enter password here :").strip()

if password == "":
    print("Password can not be empty!")
    exit()

strength_score = check_password_strength(password)

print("\n=== Password Strength ===")
match strength_score:
    case 0:
        print(f"'{password}' is very weak password!")
    case 1:
        print(f"'{password}' is weak password!")
    case 2:
        print(f"'{password}' is medium password!")
    case 3:
        print(f"'{password}' is strong password!")
    case 4:
        print(f"'{password}' is very strong password!")
    case _:
        print("Invalid Input!")

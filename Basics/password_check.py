password = input("Enter your password: ")


def password_manager(password: str):
    accumulation = 0
    hasDigits = any(x.isdigit() for x in password)
    hasUppercase = any(x.isupper() for x in password)
    hasLowercase = any(x.islower() for x in password)
    hasSymbols = any(not x.isalnum() for x in password)

    record = [hasDigits, hasUppercase, hasLowercase, hasSymbols]

    for paper in record:
        if paper:
            print(paper)
            accumulation += 1

    if accumulation >= 4 and len(password) >= 8:
        print("Strong password")
    elif accumulation >= 2 and len(password) >= 6:
        print("Medium password")
    else:
        print("Weak password")


def main():
    password_manager(password)


main()

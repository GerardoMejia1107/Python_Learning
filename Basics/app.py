import math

# user_input = int(input("Type a year: "))


# Function to check if a year is a leap year or not
def leap_year(year):
    if (year % 100 != 0) and (year % 4 == 0):
        print("It is a leap")
    elif year % 400 == 0:
        print("It is a leap")
    else:
        print("It is not a leap")


def prime_number(number: int) -> bool:
    limite: int = int(math.sqrt(number))

    if number <= 1:
        return False
    elif number == 2:
        return True
    elif number % 2 == 0:
        return False

    for i in range(3, limite + 1, 2):
        if number % i == 0:
            return False

    return True


def main():
    if prime_number(20):
        print("PRIME")
    else:
        print("NOT PRIME")


main()

# Lower case goes from 97 to 122
# Upper case goes from 65 to 90


user_input = input("Write your word: ")


def get_numerical_code(word: str, shift: int = 3):
    list_of_codes = []
    for letter in word:
        list_of_codes.append(((ord(letter) - ord("a") + shift) % 26) + ord("a"))
    for code in list_of_codes:
        print(chr(code), end="")


def main():
    get_numerical_code(user_input)


main()

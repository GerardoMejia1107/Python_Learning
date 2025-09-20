def palindrome(sentence: str) -> bool:
    clea_up = sentence.replace(" ", "").lower()
    palin = (sentence[::-1]).replace(" ", "").lower()

    if clea_up == palin:
        return True
    else:
        return False


def main():
    if palindrome("Anita lava la tina"):
        print("Is a palindrome")
    else:
        print("Is not a palindrome")


main()

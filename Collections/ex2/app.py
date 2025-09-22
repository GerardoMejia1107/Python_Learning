import string

def check_criteria(password: str) -> list[bool]:
  hasUppercase = any(char.isupper() for char in password)
  hasLowercase = any(char.islower() for char in password)
  hasDigit = any(char.isdigit() for char in password)
  hasSymbols = any(char in string.punctuation for char in password)
  isLongEnough = len(password) >= 12

  return [hasUppercase, hasLowercase, hasDigit, hasSymbols, isLongEnough]

def test_check_criteria(password: str):
  checks = check_criteria(password)
  counter = 0;
  
  for check in checks:
    if check:
      counter += 1

  if counter == 5:
    print("Strong password")
  elif counter >= 3:
    print("Moderate password")
  else:
    print("Weak password")

  
def main():
  password = input("Enter your password: ")
  test_check_criteria(password) 

main()

def add(a: float, b: float) -> float:
  return a + b

def subtract(a: float, b: float) -> float:
  return a - b

def multiply(a: float, b: float) -> float:
  return a * b

def divide(a: float, b: float) -> float:
  try:
    return a / b
  except ZeroDivisionError:
    return float('inf') 
  

operations = {"+": add, "-": subtract, "*": multiply, "/": divide}
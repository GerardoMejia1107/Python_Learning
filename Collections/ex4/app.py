from operations import operations

def calculate(a: float, b: float, operator: str) :
  for op in operations:
    if operator  == op:
      return operations[operator](a, b)


print(calculate(10, 0, "/"))
def basic_math_list(a: int, b: int) -> list:
    results = []
    results.append(a + b)
    results.append(a - b)
    results.append(a / b)
    results.append(a * b)
    return results

a = int(input("enter first number "))
b = int(input("enter second number "))
print(basic_math_list(a, b))
num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))
operation = input("Введите операцию: ")

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        print("Ошибка: деление на ноль нельзя")
elif operation == "//":
    if num2 != 0:
        result = num1 // num2
    else:
        print("Ошибка: деление на ноль нельзя")
elif operation == "%":
    if num2 != 0:
        result = num1 % num2
    else:
        print("Ошибка: деление на ноль нельзя")
elif operation == "**":
    result = num1 ** num2
elif operation == "==":
    result = num1 == num2
elif operation == "!=":
    result = num1 != num2
elif operation == ">":
    result = num1 > num2
elif operation == "<":
    result = num1 < num2
elif operation == ">=":
    result = num1 >= num2
elif operation == "<=":
    result = num1 <= num2
elif operation == "and":
    result = bool(num1) and bool(num2)
elif operation == "or":
    result = bool(num1) or bool(num2)
elif operation == "not":
    result = not bool(num1)
elif operation == "&":
    result = int(num1) & int(num2)
elif operation == "|":
    result = int(num1) | int(num2)
elif operation == "^":
    result = int(num1) ^ int(num2)
elif operation == "~":
    result = ~int(num1)
elif operation == "<<":
    result = int(num1) << int(num2)
elif operation == ">>":
    result = int(num1) >> int(num2)
elif operation == "in":
    result = num1 in num2
elif operation == "not in":
    result = num1 not in num2
elif operation == "is":
    result = num1 is num2
elif operation == "not is":
    result = num1 is not num2
else:
    print("Ошибка: неверная операция")

print(f"Результат: {result}")
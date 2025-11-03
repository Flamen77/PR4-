import calculator

operations = {
    '+': calculator.add,
    '-': calculator.subtract,
    '*': calculator.multiply,
    '/': calculator.divide
}

try:
    num1 = float(input("Введіть перше число: "))
    num2 = float(input("Введіть друге число: "))
    operation = input("Введіть операцію (+, -, *, /): ").strip()
    
    if operation in operations:
        result = operations[operation](num1, num2)
        print(f"Результат: {num1} {operation} {num2} = {result}")
    else:
        print("Невірна операція! Будь ласка, виберіть одну з: +, -, *, /")
        
except ValueError:
    print("Помилка: Будь ласка, введіть коректні числа!")
except Exception as e:
    print(f"Сталася помилка: {e}")
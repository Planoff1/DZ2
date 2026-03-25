def find_squares(num: int) -> int:
    return num * num

def find_middle(num1: int, num2: int, num3: int) -> int:
    return (num1 + num2 + num3) // 3

def find_hours(num: int) -> str:
    h = num // 60
    m = num % 60
    return f"{h} год {m} хв"

def find_discount(num1: int, num2: int) -> int:
    return num1 - (num1 * num2 // 100)

def find_last_number(num: int) -> int:
    return num % 10

def find_perimetre(num1: int, num2: int) -> int:
    return num1 * 2 + num2 * 2

def print_one_by_one(num: int):
    thousands = num // 1000
    hundreds = (num // 100) % 10
    tens = (num // 10) % 10
    ones = num % 10
    # Виводимо кожну цифру окремо
    print(thousands)
    print(hundreds)
    print(tens)
    print(ones)



print("Введіть число для обчислення квадрату: ")
num = int(input())
print(find_squares(num))

print("Введіть 3 числа через пробіл")  # ввести через пробіл
num1, num2, num3 = map(int, input().split())
print(find_middle(num1, num2, num3))

print("Введіть кількість хвилин")
num = int(input())
print(find_hours(num))

print("Введіть суму і знижку через пробіл цілі числа")
num1, num2 = map(int, input().split())
print(find_discount(num1, num2))

print("Введіть число")
num = int(input())
print(find_last_number(num))

print("Введіть довжини двох сторін прямокутника")
num1, num2 = map(int, input().split())
print(find_perimetre(num1, num2))

print("Введіть 4х значне ціле число")
num = int(input())
print_one_by_one(num)

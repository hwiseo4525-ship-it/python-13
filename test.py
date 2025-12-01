#39
def print_numbers(n):
    for i in range(0, n + 1):
        if i % 2 == 1:
            print(i, end=' ')

num = int(input("양수를 입력하세요: "))
print_numbers(num)


#40
def print_numbers(n):
    if n % 3 == 0:
        print("3의 배수입니다.")

num = int(input("숫자를 입력하세요: "))
print_numbers(num)


#41
def print_numbers(a, b, c, d):
    maximum = max(a, b, c, d)
    minimum = min(a, b, c, d)
    return maximum, minimum

a, b, c, d = map(int, input("숫자 4개 입력: ").split())
max_val, min_val = print_numbers(a, b, c, d)

print("최댓값: ", max_val)
print("최솟값: ", min_val)


#42
def print_odds(n):
    for i in range(n + 1):
        if i % 2 == 1:
            print(i, end=' ')
num = int(input("양수를 입력하세요: "))

if num > 0:
    print_odds(num)


#43
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
num = int(input("숫자를 입력하세요: "))

if num >= 0:
    print(f"{num}! = {factorial(num)}")


#44
def print_sum(i, j):
    total = 0
    for a in range(1, i + 1):
        for b in range(1, j + 1):
            if a * b >= 30:
                total += a * b
    return total

i = int(input("숫자를 입력하세요: "))
j = int(input("숫자를 입력하세요: "))

if 2 <= i <= 9 and 2 <= j <= 9:
    result = print_sum(i, j)
    print("합:", result)


#45
def list_sum(numbers):
    total = 1
    for n in numbers:
        total += n
    return total

a = [1, 2, 3, 4, 5]
result = list_sum(a)
print("합: ", result)
print("=== 간단 계산기 ===")
a = float(input("첫 번째 숫자: "))
b = float(input("두 번째 숫자: "))
op = input("연산자 (+, -, *, /): ")

if op == "+":
    print("결과:", a + b)
elif op == "-":
    print("결과:", a - b)
elif op == "*":
    print("결과:", a * b)
elif op == "/":
    print("결과:", a / b)
else:
    print("잘못된 연산자예요!")
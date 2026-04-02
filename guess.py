import random

print("=== 숫자 맞추기 게임 ===")
print("1~100 사이의 숫자를 맞춰보세요!")

answer = random.randint(1, 100)
count = 0

while True:
    guess = int(input("숫자 입력: "))
    count += 1

    if guess < answer:
        print("더 큰 숫자예요! ↑")
    elif guess > answer:
        print("더 작은 숫자예요! ↓")
    else:
        print(f"🎉 정답! {count}번 만에 맞췄어요!")
        break
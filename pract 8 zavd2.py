
import random
import string
import math

msg = input("Введіть повідомлення для шифрування: ")
N = int(input("Введіть число N: "))

length = len(msg)
k = math.ceil(math.sqrt(length))
target_len = k * k

if length < target_len:
    msg += ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(target_len - length))

parts = [msg[i:i+N] for i in range(0, len(msg), N)]

print("\n Зашифроване повідомлення:")
for i in range(N):
    for part in parts:
        if i < len(part):
            print(part[i], end=' ')
    print()
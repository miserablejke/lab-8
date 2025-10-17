N = int(input("Скільки слів ви хочете ввести? "))
words = []

print("Введіть слова:")
for i in range(N):
    word = input().strip() 
    words.append(word)

unique_words = []
for w in words:
    if w not in unique_words:
        unique_words.append(w)

result = " ".join(unique_words)
print("\nРезультат:", result)

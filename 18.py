import random

secret_number = random.randint(1, 10)
print("Я загадав число від 1 до 10. Спробуй вгадати!")

guess = int(input("Твоя відповідь: "))

if guess == secret_number:
    print("Вітаю! Ти вгадав!")
else:
    print(f"Шкода, але я загадав число {secret_number}.")
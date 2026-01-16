import time
import random

users = {}
cards = []

def register():
    username = input("Введите логин: ")
    if username in users:
        print("Такой пользователь уже есть")
        return False
    password = input("Введите пароль: ")
    if len(password) < 5:
        print("Пароль слишком короткий")
        return False
    users[username] = password
    print("Регистрация успешна!")
    return True

def login():
    username = input("Логин: ")
    password = input("Пароль: ")
    if users.get(username) == password:
        print("Вход выполнен")
        return username
    else:
        print("Неверные данные")
        return None

def add_card():
    question = input("Введите вопрос: ")
    answer = input("Введите ответ: ")
    cards.append({"q": question, "a": answer})
    print("Карточка добавлена!")

def quiz():
    if not cards:
        print("Карточек пока нет!")
        return
    correct_count = 0
    for i in range(len(cards)):
        card = random.choice(cards)
        print(f"Вопрос {i+1}: {card['q']}")
        start = time.time()
        answer = input("Ответ: ")
        end = time.time()
        if end - start > 30:
            print("Время вышло! Переходим к следующему вопросу.")
            continue
        if answer == card["a"]:
            print("Верно!")
            correct_count += 1
        else:
            print("Неверно!")
    print(f"Правильных ответов: {correct_count}/{len(cards)}")

def main_menu(username):
    while True:
        print(f"\nГлавное меню ({username}):")
        print("1. Добавить карточку")
        print("2. Викторина")
        print("3. Выйти")
        choice = input("Выберите действие: ")
        if choice == "1":
            add_card()
        elif choice == "2":
            quiz()
        elif choice == "3":
            print("Выход из программы")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

# Начало программы
while True:
    print("\n1. Регистрация")
    print("2. Вход")
    print("3. Выход")
    choice = input("Выберите действие: ")
    if choice == "1":
        user = register()
        if user:
            main_menu(user)
    elif choice == "2":
        user = login()
        if user:
            main_menu(user)
    elif choice == "3":
        print("Выход из программы")
        break
    else:
        print("Неверный выбор. Попробуйте снова.")
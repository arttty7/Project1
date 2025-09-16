def function_1(text):
    """Напишіть функцію, яка приймає (рядок) як аргумент і виводить її у консоль."""
    if not isinstance(text, str):
        print(f"[Error] {text} = це не рядок. Тип: {type(text)}")
        return

    print(text)


def function_2(text):
    """Напишіть функцію, яка приймає і виводить інформацію про його (чи є всі літери великими, всі малими, чи змішані)."""
    if not isinstance(text, str):
        print(f"[Error] {text} = це не рядок. Тип: {type(text)}")
        return

    if text.isupper():
        print(f"{text} = Всі літери великі")
    elif text.islower():
        print(f"{text} = Всі літери маленькі")
    else:
        print(f"{text} = Рядок змішаний")


def function_3(word):
    """ Використовуючи, сформуйте список літер слова smogtether у верхньому регістрі """
    if not isinstance(word, str):
        print(f"[Error] {word} = це не рядок. Тип: {type(text)}")
        return

    print([ch.upper() for ch in word])
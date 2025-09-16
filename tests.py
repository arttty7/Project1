from functions import *
from generator import *

if __name__ == "__main__":
    data_tests = [
        "Привіт!",
        1,
        [1, 2, '3'],
        {'1': 1, '2': 2},
        "smogtether",
        "ВЕЛОСИПЕД",
        "ТаКсІ",
        "stop",
        True

    ]
    for test in data_tests:
        function_1(test)
    print('---------------------------------')

    for test in data_tests:
        function_2(test)
    print('---------------------------------')

    function_3('smogtether')
    print('---------------------------------')

    gen = generator()
    for _ in range(10):
        print(next(gen))
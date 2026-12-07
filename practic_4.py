"""Работа с массивом"""
import numpy as np
from numpy.ma.core import choose


def show_menu():
    """Показывает меню"""
    print('\n---- МЕНЮ ----')
    print('1. Ввод размера массива')
    print('2. Создание массива')
    print('3. Просмотр массива')
    print('4. Выполнение встроенных функций')
    print('5. Выход')


def show_menu_create_array():
    print("\n---- СПОСОБЫ СОЗДАНИЯ ----")
    print('1. Вручную')
    print('2. Автоматически')
    print('3. НАЗАД')


def show_menu_functions():
    print("\n---- Функции ----")
    print('a. Получение нового массива путём деления всех элементов'
          ' на её больший элемент (УСЛОВИЕ: не все элементы'
          ' равны 0)'
          )
    print('b. Сортировка по возрастанию')
    print('c. Поменять местами первую и последнюю строку')
    print('d. Поиск столбца с наибольшей суммой элементов')
    print('e. Поиск номера строки и столбца максимального элемента')
    print('q. НАЗАД')



def size_input():
    """Создаёт размер массива"""
    print("\n----РАЗМЕР----")
    while True:
        try:
            rows, columns = map(int, input("Введите размер массива (через пробл): ").split())
        except ValueError:
            print("Ошибка. Введите целое число")
            continue
        if rows < 1 or columns < 1:
            print('Ошибка. Число не должно быть меньше 1')
            continue
        else:
            break
    print("Размер массива задан")
    return rows, columns


def array_creation(rows, columns):
    new_array = np.zeros((rows, columns), dtype=int)
    while True:
        show_menu_create_array()
        try:
            choice = int(input("Ваш вариант: "))
        except ValueError:
            print('Ошибка. Введите целое число')
            continue

        if choice == 1:
            """Вручную"""
            for i in range(rows):
                for j in range(columns):
                   new_array[i, j] = int(input(f"Введите элемент [{i}][{j}]: "))
            print("Массив создан")

        elif choice == 2:
            """Автоматически"""
            rng = np.random.default_rng()
            new_array = rng.integers(1,101,size=(rows, columns))
            print("Массив создан")

        elif choice == 3:
            """Назад"""
            return new_array


def view_array(rows, array):
    print('\n----МАССИВ----')
    for row in array:
        print(*row)


def array_functions(array):
    while True:
        show_menu_functions()
        choice = input("\nВаш выбор: ")
        choice = choice.lower()
        if choice == 'a':
            array = division_maximum(array)

        elif choice == 'b':
            array = sorted_array(array)

        elif choice == 'c':
            array = string_replacement(array)

        elif choice == 'd':
            find_maximum_sum(array)

        elif choice == 'e':
            find_maximum_element(array)

        elif choice == 'q':
            return array

        else:
            print('Такой операции нету')


def division_maximum(array):
    array = np.round(array / np.max(array),3)
    print('\n----РЕЗУЛЬТАТ-----')
    for row in array:
        print(*row)
    return array


def sorted_array(array):
    array = np.sort(array, axis=None).reshape(array.shape)
    print('\n----РЕЗУЛЬТАТ-----')
    for row in array:
        print(*row)
    return array


def string_replacement(array):
    array[[0,-1]]=array[[-1,0]]
    print('\n----РЕЗУЛЬТАТ-----')
    for row in array:
        print(*row)
    return array


def find_maximum_sum(array):
    col_sums = array.sum(axis=0)
    max_col_index = np.argmax(col_sums)
    print('\n----РЕЗУЛЬТАТ-----')
    print(f"Индекс столбца (нумерация с 0): {max_col_index}")
    print(f"Максимальная сумма: {col_sums[max_col_index]}")

def find_maximum_element(array):
    row_idx, col_idx = np.unravel_index(np.argmax(array), array.shape)
    print("\n-----РЕЗУЛЬТАТ-----")
    print("Максимальное значение:", array[row_idx, col_idx])
    print("Индекс строки (нумерация с 0):", row_idx)
    print("Индекс столбца (нумерация с 0):", col_idx)


def main():
    rows, columns = 1, 1
    array = np.zeros((rows, columns), dtype=int)
    while True:
        show_menu()
        try:
            choice = int(input("\nВаш выбор: "))
        except ValueError:
            print('Ошибка. Введите целое число')
            continue

        if choice == 1:
            rows, columns = size_input()

        elif choice == 2:
            array = array_creation(rows, columns)

        elif choice == 3:
            view_array(rows, array)

        elif choice == 4:
            array_functions(array)

        elif choice == 5:
            break

        else:
            print('Нету такой операции')


if __name__ == '__main__':
    main()
    print('Работа завершена')


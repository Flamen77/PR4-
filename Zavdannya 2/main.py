import utilities

numbers_list = [12, 45, 23, 67, 89, 34, 56, 78, 90, 15]

average = utilities.calculate_average(numbers_list)
max_number = utilities.find_max(numbers_list)
min_number = utilities.find_min(numbers_list)

print(f"Список чисел: {numbers_list}")
print(f"Середнє арифметичне: {average:.2f}")
print(f"Найбільше число: {max_number}")
print(f"Найменше число: {min_number}")

print("\nДодатковий аналіз:")
even_numbers = [num for num in numbers_list if utilities.is_even(num)]
odd_numbers = [num for num in numbers_list if not utilities.is_even(num)]

print(f"Парні числа: {even_numbers}")
print(f"Непарні числа: {odd_numbers}")
print(f"Кількість парних чисел: {len(even_numbers)}")
print(f"Кількість непарних чисел: {len(odd_numbers)}")
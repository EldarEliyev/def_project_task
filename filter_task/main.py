def get_even_numbers(number):
    return number % 2 == 0

numbers = [1, 2, 3, 4, 5, 6]
result = filter(get_even_numbers, numbers)
print(list(result))
# 1.Виконайте перевод списка температур в градусах Фаренгейта, але з використанням map та filter
# celsius = [-300, -40, 0, 25, 36.6, 100]
# valid = filter(lambda c: c >= -273.15, celsius)
# F = list(map(lambda c: round(c * 9 / 5 + 32, 2), valid))
# print(F)

# 2.Дано список чисел. Використовуйте map для піднесення кожного числа до квадрату та filter для відбору тільки тих чисел, що є парними.
# numbers = [1, 2, 3, 4, 5, 6]
# even_squares = list(filter(lambda x: x % 2 == 0, map(lambda x: x ** 2, numbers)))

# print(even_squares)

# 3.Вам дано речення у вигляді рядка. Розділіть речення на слова та використовуйте map для створення списку, що містить довжини кожного слова у реченні.
# sentence = "Python робить програмування простим і цікавим"
# lengths = list(map(len, sentence.split()))

# print(lengths)

# 4.Маючи список імен, використайте спочатку filter, щоб відібрати тільки унікальні імена,
# а потім map для перетворення кожного імені у формат "Ім'я Прізвище", додавши фіктивне прізвище "Smith" до кожного імені.

# names = ["Anna", "Ivan", "Anna", "Olha", "Ivan"]
# seen = set()

# unique = filter(lambda n: not (n in seen or seen.add(n)), names)
# full_names = list(map(lambda n: f"{n} Smith", unique))
# print(full_names)
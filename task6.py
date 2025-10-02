numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10]
prime_numbers = list(filter(lambda x: x > 1 and all(x % i != 0 for i in range(2, x)), numbers))

print(prime_numbers)

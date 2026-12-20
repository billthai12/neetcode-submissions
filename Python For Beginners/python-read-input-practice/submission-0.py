def add_two_numbers() -> int:
    ints = input()
    x, y = ints.split(",")
    x = int(x)
    y = int(y)
    result = x + y
    return result

# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())

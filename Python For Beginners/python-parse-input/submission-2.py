from typing import List

def read_integers() -> List[int]:
    number_string = input()
    result = [int(x) for x in number_string.split(",")]


    return result

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())

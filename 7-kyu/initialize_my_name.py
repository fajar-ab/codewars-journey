# Rank  : 7 kyu
# Title : Initialize my name
# Link  : https://www.codewars.com/kata/5768a693a3205e1cc100071f


def initialize_names(name):
    match name.split():
        case [first, *middle, last] if middle:
            initials = " ".join(f"{m[0]}." for m in middle)
            return f"{first} {initials} {last}"
        case _:
            return name

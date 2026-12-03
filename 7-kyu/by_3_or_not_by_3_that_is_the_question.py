# Rank  : 7 kyu
# Title : By 3, or not by 3? That is the question . . .
# Link  : https://www.codewars.com/kata/59f7fc109f0e86d705000043


def divisible_by_three(num_str: str):
    number = sum(map(int, num_str))

    while number >= 3:
        number -= 3

    return number == 0


print(divisible_by_three("123"))
print(divisible_by_three("100853"))
print(divisible_by_three("33333333"))

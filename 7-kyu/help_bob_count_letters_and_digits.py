# Rank  : 7 kyu
# Title : Help Bob count letters and digits.
# Link  : https://www.codewars.com/kata/5738f5ea9545204cec000155


def count_letters_and_digits(s):
    return sum(c.isalnum() for c in s)


print(count_letters_and_digits("n!!ice!!123"), 7)

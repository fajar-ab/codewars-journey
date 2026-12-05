# Rank  : 7 kyu
# Title : Maximum Gap (Array Series #4)
# Link  : https://www.codewars.com/kata/5a7893ef0025e9eb50000013


from itertools import pairwise


def max_gap(numbers):
    return max(b - a for a, b in pairwise(sorted(numbers)))


print(max_gap([13, 10, 2, 9, 5]), 4)

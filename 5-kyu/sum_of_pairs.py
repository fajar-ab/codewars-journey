# Rank  : 5 kyu
# Title : Sum of Pairs
# Link  : https://www.codewars.com/kata/54d81488b981293527000c8f


def sum_pairs(ints, s):
    values = set()

    for number in ints:
        target = s - number

        if target in values:
            return [target, number]

        values.add(number)

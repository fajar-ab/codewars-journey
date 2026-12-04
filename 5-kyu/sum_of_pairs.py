# Rank  : 5 kyu
# Title : Sum of Pairs
# Link  : https://www.codewars.com/kata/54d81488b981293527000c8f


def sum_pairs(ints, s):
    seen = set()

    for number in ints:
        if (complement := s - number) in seen:
            return [complement, number]

        seen.add(number)

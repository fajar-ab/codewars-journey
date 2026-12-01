# Rank  : 7 kyu
# Title : Is n divisible by (...)?
# Link  : https://www.codewars.com/kata/558ee8415872565824000007


def is_divisible(*arr):
    if not arr:
        return True

    n, *other = arr

    return all(n % i == 0 for i in other)

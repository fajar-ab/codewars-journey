# Rank  : 7 kyu
# Title : Is n divisible by (...)?
# Link  : https://www.codewars.com/kata/558ee8415872565824000007


def is_divisible(n, *args):
    return all(n % a == 0 for a in args)

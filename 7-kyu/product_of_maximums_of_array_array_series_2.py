# Rank  : 7 kyu
# Title : Product Of Maximums Of Array (Array Series #2)
# Link  : https://www.codewars.com/kata/5a63948acadebff56f000018


from math import prod


def max_product(lst, n_largest_elements):
    return prod(sorted(lst)[-n_largest_elements:])

# Rank  : 7 kyu
# Title : Reverse the bits in an integer
# Link  : https://www.codewars.com/kata/5959ec605595565f5c00002b


def reverse_bits(n):
    return int(format(n, "b")[::-1], base=2)

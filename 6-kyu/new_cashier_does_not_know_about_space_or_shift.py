# Rank  : 6 kyu
# Title : New Cashier Does Not Know About Space or Shift
# Link  : https://www.codewars.com/kata/5d23d89906f92a00267bb83d


import re


def get_order(order):
    pattern = (
        r"(burger)|(fries)|(chicken)|(pizza)|"
        r"(sandwich)|(onionrings)|(milkshake)|(coke)"
    )

    hasil = sorted(re.finditer(pattern, order), key=lambda m: m.lastindex or 0)

    return " ".join(m.group().capitalize() for m in hasil)

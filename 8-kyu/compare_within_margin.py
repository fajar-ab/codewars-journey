# Rank  : 8 kyu
# Title : Compare within margin
# Link  : https://www.codewars.com/kata/56453a12fcee9a6c4700009c


def close_compare(a, b, margin=0):
    return (a - margin > b) - (a + margin < b)

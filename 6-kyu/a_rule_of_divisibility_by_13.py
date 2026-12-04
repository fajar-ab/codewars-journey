# Rank  : 6 kyu
# Title : A Rule of Divisibility by 13
# Link  : https://www.codewars.com/kata/564057bc348c7200bd0000ff


def thirt(n):
    s = sum(int(number) * pow(10, i, 13) for i, number in enumerate(str(n)[::-1]))
    return s if n == s else thirt(s)

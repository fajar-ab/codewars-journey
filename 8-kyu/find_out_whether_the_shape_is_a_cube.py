# Rank  : 8 kyu
# Title : Find out whether the shape is a cube
# Link  : https://www.codewars.com/kata/58d248c7012397a81800005c


def cube_checker(volume, side):
    return volume > 0 and side > 0 and side**3 == volume

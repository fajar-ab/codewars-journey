# Rank  : 7 kyu
# Title : See You Next Happy Year
# Link  : https://www.codewars.com/kata/5ae7e3f068e6445bc8000046


def next_happy_year(year):
    happy_year = year + 1

    while len(str(happy_year)) != len(set(str(happy_year))):
        happy_year += 1

    return happy_year

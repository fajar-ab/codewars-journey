# Rank  : 5 kyu
# Title : String incrementer
# Link  : https://www.codewars.com/kata/54a91a4883a7de5d7800009c


import re


def increment(match):
    if not (number_str := match.group()):
        return "1"

    return format(int(number_str) + 1, f"0{len(number_str)}")


def increment_string(string):
    return re.sub(r"(?<!\d)\d*$", increment, string)

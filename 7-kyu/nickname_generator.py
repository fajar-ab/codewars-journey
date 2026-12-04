# Rank  : 7 kyu
# Title : Nickname Generator
# Link  : https://www.codewars.com/kata/593b1909e68ff627c9000186


def nickname_generator(name):
    return (
        "Error: Name too short"
        if len(name) < 4
        else name[:4]
        if name[2] in "aeiou"
        else name[:3]
    )

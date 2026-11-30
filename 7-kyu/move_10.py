# Rank  : 7 kyu
# Title : Move 10
# Link  : https://www.codewars.com/kata/57cf50a7eca2603de0000090


def move_ten(st):
    table = str.maketrans(
        "abcdefghijklmnopqrstuvwxyz",
        "klmnopqrstuvwxyzabcdefghij",
    )

    return st.translate(table)

# Rank  : 7 kyu
# Title : Changing letters
# Link  : https://www.codewars.com/kata/5831c204a31721e2ae000294


def swap(st):
    return st.translate(str.maketrans("aiueo", "AIUEO"))

# Rank  : 8 kyu
# Title : Enumerable Magic #20 - Cascading Subsets
# Link  : https://www.codewars.com/kata/545af3d185166a3dec001190


def each_cons(lst, n):
    return [lst[i : i + n] for i in range(len(lst) - n + 1)]


print(each_cons([1, 2, 3, 4], 2))

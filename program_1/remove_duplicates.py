#remove duplicates from a list
lst = [1, 2, 3, 2, 4, 1, 5]

new_lst = []
[new_lst.append(i) for i  lst if i not in new_lst]

print(new_lst)
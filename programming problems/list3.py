def count_items(lst):
    counts = {}
    for item in lst:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1
    return counts

my_list = [2, 3, 2, 67, 9, 21, 17]
counts = count_items(my_list)
print(counts)


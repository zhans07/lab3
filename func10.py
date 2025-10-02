def unique_list(l):
    new = []
    for i in l:
        if i not in new:
            new.append(i)
    return new

numbers = [1, 2, 2, 3, 4, 4, 5]
print(unique_list(numbers))  

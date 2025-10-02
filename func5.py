def permut(s):
    if len(s) == 1:
        return [s]
    result = []
    for i in range(len(s)):
        a = s[i]
        b = s[:i] + s[i+1:]
        for p in permut(b):
            result.append(a + p)
    return result

string = input("Enter string: ")
for p in permut(string):
    print(p)

    
    
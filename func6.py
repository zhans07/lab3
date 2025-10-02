def reverse():
    s = input("Enter a sentence: ")
    a = s.split()             
    b = a[::-1]  
    return " ".join(b)  

result = reverse()
print(result)

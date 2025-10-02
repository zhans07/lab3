from myfunctions import palind, funcc, has_33

gram = int(input("enter the gramm: "))
print(funcc()) 

print(has_33([1, 3, 3]))      
print(has_33([1, 3, 1, 3]))   
print(has_33([3, 1, 3]))      

word = input("Enter a word or phrase: ")
print(palind(word))
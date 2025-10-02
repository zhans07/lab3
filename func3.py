def func(numh, numl):
    r = (l-2*h)/2
    ch = (4*h-l)/2
    return r, ch
    
h = int(input("head: "))
l = int(input("legs: "))
rabb, chik = func(h, l)
print("rabbit: ", rabb, "chiken: ", chik )

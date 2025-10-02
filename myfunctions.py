def funcc():
    ounces = 28.3495231
    b = gram/ounces
    return b
gram = int(input("enter the gramm: "))
print(funcc()) 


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


def palind(text):
    text = text.replace(" ", "").lower()
    n = len(text)
    for i in range(n // 2):
        if text[i] != text[n - i - 1]:
            return "not a palindrome"
    return "palindrome"

def has_33(nums):
    for i in range(len(nums)-1):      
        if nums[i] == 3 and nums[i+1] == 3:
            return True
    return False



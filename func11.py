def palind(text):
    text = text.replace(" ", "").lower()
    n = len(text)
    for i in range(n // 2):
        if text[i] != text[n - i - 1]:
            return "not a palindrome"
    return "palindrome"

word = input("Enter a word or phrase: ")
print(palind(word))
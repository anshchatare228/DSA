# palindrome
num = 12212
og = num
rev = 0

while num > 0:
    last_digit = num % 10
    if last_digit > 0:
        rev = rev*10 + last_digit
    num = num // 10

if rev == og:
    print("The given number is a palindrome")
else:
    print("The given number is not a palindrome")   



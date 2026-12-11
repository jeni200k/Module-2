num = int(input("Enter a number: "))
temp = num
rev = 0

while temp > 0:
    digit = temp % 10
    rev = (10 * rev) + digit
    temp = temp // 10

if rev == num:
    print("Palindrome")
else:
    print("Not a palindrome")
n=int(input("Enter a number: "))
c=n
rev=0
while n!=0:
    rev=rev*10+(n%10)
    n=n//10

if rev==c:
    print(f"{rev} is a palindrome number")
else:
    print(f"{rev} is not a palindrome number")

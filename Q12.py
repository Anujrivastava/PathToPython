ms=input("Enter a string:")
rev=""
for i in range (len(ms),0,-1):
    rev+=ms[i-1]
if ms==rev:
    print(f"{ms} is palindrome")
else:
    print(f"{ms} is not palindrome")
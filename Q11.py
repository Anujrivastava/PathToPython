ms=input("Enter a string:")
rev=""
for i in range (len(ms),0,-1):
    rev+=ms[i-1]
print(rev)
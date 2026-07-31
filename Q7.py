n=int(input("Enter a number:"))
se=0
so=0
for i in range(1,n+1):
    if i%2==0:
        se+=i
    else:
        so+=i
print(f"The sum of even numbers from 1 to {n} is {se}")
print(f"The sum of odd numbers from 1 to {n} is {so}")
import random 
n=random.randint(1,100)
c=1
o=int(input("Enter a number between 1 and 100: "))
while o!=n:
  if o<n:
    print("Your guess is low")
  elif o>n:
    print("Your guess is high")
  o=int(input("Enter a number between 1 and 100: "))
  c+=1
print("You guessed it right")
print(f"You guessed the number in {c} attempts")

a=input("Enter a string: ")
a=a.replace(" ", "")
alpha=0
num=0
sc=0
for i in range(len(a)):
  if a[i].isalpha():
    alpha+=1
  elif a[i].isdigit():
    num+=1
  else:
    sc+=1
print("Alphabets:", alpha)
print("Numbers:", num)
print("Special Characters:", sc)
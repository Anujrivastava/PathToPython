l=[4,8,2,9,1]
max_value = l[0]
index=0
for i in range(len(l)):
    if l[i] > max_value:
        max_value = l[i]
        index = i
print("Largest value:", max_value)
print("Index:", index)
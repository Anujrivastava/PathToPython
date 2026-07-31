l=[4,8,2,9,1]
mv=l[0]
smv=l[1]
for i in range(len(l)):
    if l[i] > mv:
        smv=mv
        mv=l[i]
    elif l[i] > smv and l[i] != mv:
        smv=l[i]
print("Second largest value:", smv)
print("Largest value:", mv)
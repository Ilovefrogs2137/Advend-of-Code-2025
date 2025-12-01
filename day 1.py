file=open("./day 1.txt","r")
left_tab=[]
right_tab=[]
for line in file:
    if line[0]=="L":
      left_tab.append(line)
    elif line[0]=="R":
        line=line-'\n'
      right_tab.append(line)
print(right_tab)
# print(left_tab)

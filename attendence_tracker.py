x=int(input("input no of classes present: "))
y=int(input("total classes held: "))
z=int(3*y-4*x)
print("no of clases to attend is:  ",z)
no_days=z//7
classes=z%7
print("you have to attend" , no_days, " days and", classes ,"classes")

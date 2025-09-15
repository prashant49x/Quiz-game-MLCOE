nums=[]
n=int(input("no of el: "))
for i in range(n):
    b=int(input("enter element: "))
    nums.append(b)
print(nums)

target=int(input("enter target nos: "))

for i in range(0,n):
    for j in range(1,n):
        if nums[i]+nums[j]==target:
            print([i,j])
            continue
        
 
    

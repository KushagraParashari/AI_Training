num = int(input("enter the number : "))
sume=0
sumo=0
e=0
o=0
for i in range(1, num+1):
    if(i%2==0):
        print(i)
        sume+=i
        e+=1
for i in range(1,num+1):
    if(i%2!=0):
        print(i)
        sumo+=i
        o+=1

print(f"sum of even is {sume}")
print(f"sum of odd is {sumo}")
print(f"count of even is {e}")
print(f"count of odd is {o}")





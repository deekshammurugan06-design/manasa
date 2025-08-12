set1=set()
set2=set()
for i in range(1,5):
    set1.add(i)
for i in range(3,6):
    set2.add(i)
print("set1 elements",set1)
print("set2 elements",set2)
set3=(set1|set2)
print("union of set",set3)
set4=set1&set2
print("sets Interection",set4)
if set3>set4:
    print("set3 is greater")
elif set3<set4:
    print("set3 is smaller")
else:
    print("both are equel")
set5=set1-set2
print("elements not in set1",set5)
if set4<set3:
    print("s4 is sub of s3")
if set4.isdisjoint(set5):
    print("there is no comment in both")
set5.clear()
print(set5) 

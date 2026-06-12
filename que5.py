#tuple and set
# #print only unique 
set={"c","c++","ml","python","c"}
print(set)

#union,intersection 
a={"c","c++","ml"}
b={"c","python","dl"}
print(a|b)

#intersection
a={"c","c++","ml"}
b={"c","python","dl"}
print(a&b)

#defference
a={"c","c++","ml"}
b={"c","python","dl"}
print(a-b)

#tuple
tup=("pune","bpl","indore","mp","up")
count=0
for i in tup:
    if i=="pune":
       count+=1
print(count)

#or 
count=tup.count("pune")
print(count)

#dictionary
dic={"name":"raddho", "age": 20,"marks":89}

#add one more student
dic["student"]="renuka"
print(dic)

#update marks 
dic["marks"]=90
print(dic)


#delete student
del dic["student"]
print(dic)

#loop print key and values both
for key,value in dic.items():
    print(key,value)


# mylist=[1,2,7,89,3,4]
# n=len(mylist)
# for i in  range(n-1):
#     for j in range(n-i-1):
#           if mylist[j] > mylist[j+1]:
#            mylist[j], mylist[j+1] = mylist[j+1], mylist[j]

# print(mylist)


def show(n):
    x=len(n)
    for i in range(x-1):
        for j in range(x-i-1):
            if n[j]>n[j+1]:
                n[j],n[j+1]=n[j+1],n[j]
                
    return n

num=[1,3,2,6,9,6]
print(show(num))
                
                
    
    
                
                
                
    















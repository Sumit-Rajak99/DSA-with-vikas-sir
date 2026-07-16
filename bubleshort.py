# a=[1,2,6,68,9]   value of array
# for i in a:
#     print(i)



#  index of array
# a=[1,2,6,68,9]
# for i in range(len(a)):
#     print(a[i]) 




# without optimeze 
# a=[1,2,3,6,7,8]
# n=len(a)
# c=0

# for i in range(n):
#     for j in range(n-1):
#         c=c+1
#         if a[j]>a[j+1]:
#             t=a[j]
#             a[j]=a[j+1]
#             a[j+1]=1
# print("----------output----------")
# for i in a:
#     print(i,end=" ")
# print("total hits=",c)                




# with optimize 
a=[1,2,5,3,4]
n=len(a)
c=0

for i in range(n):
    f=False
    for j in range(n-i-1):
        c=c+1
        if a[j]>a[j+1]:
            t=a[j]
            a[j]=a[j+1]
            a[j+1]=t
            f=True
    if f==False:
        break        
print("----------output----------")
for i in a:
    print(i,end=" ")
print("total hits=",c)     



# bubble short use in dctionary order  and lexocogrphy#

    
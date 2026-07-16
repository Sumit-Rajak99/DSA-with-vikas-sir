# def table(n, i=1):
#     if i > 10:
#         return
#     print(n*i)
#     return table(n, i+1)

# table(5)


# program using recurision 
# def table(n,l):
#     if l==0:
#         return 1
#     table(n,l-1)
#     print(n*l)
# table(4,10)    


# def power(b,p):
#      if p==0:
#          return 1
#      return b*power(b,p-1)
# print(power(2,3)) 
 

 
# program using recurision 
def table(n,l):
    if l==0:
        return 1
    table(n,l-1)
    print(n*l)
table(4,10)    
 
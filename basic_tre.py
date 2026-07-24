class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
root=node("drinks")
print(root.data)   
root.left=node("hot")
print(root.left.data)
root.right=node("cold")
print(root.right.data)
root.left.left=node("tea")
print(root.left.left.data)
root.left.right=node("coffe")
print(root.left.right.data)

root.right.left=node("pepsi")








  
        
        
        
        
    
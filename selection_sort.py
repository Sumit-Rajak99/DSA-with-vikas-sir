# def selectionsort(nums):
#     n=len(nums)
#     count=0
#     for i in range(n):
#         chotu=i
#         for j in range(i+1,n):
#             count=count+1
#             if nums[chotu]>nums[j]:
#                 chotu=j
#         if chotu !=i:
#             t=nums[chotu]
#             nums[chotu]=nums[i]
#             nums[i]=t
        
#     print("count",count)    
#     return nums
# print("decending",selectionsort([5,4,3,2,1])) 
# print("accending",selectionsort([1,2,3,4,5]))   
# print("random",selectionsort([1,2,5,4,3]))                
             
def selectionsort(nums):
    n = len(nums)
    count = 0

    for i in range(n - 1):
        chotu = i

        for j in range(i + 1, n):
            count += 1
            if nums[j] < nums[chotu]:
                chotu = j

        if chotu != i:      # unnecessary swap avoid
            nums[i], nums[chotu] = nums[chotu], nums[i]

    print("count =", count)
    return nums


print(selectionsort([5,4,3,2,1]))
print(selectionsort([1,2,3,4,5]))
print(selectionsort([1,2,5,4,3]))
             
               
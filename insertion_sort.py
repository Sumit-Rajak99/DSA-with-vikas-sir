# def insertion_sort(nums):
#     n = len(nums)
#     print(n)
#     for i in range(1, n):
#         j = i

#         while j > 0 and nums[j] < nums[j - 1]:
#             t=nums[j]
#             nums[j]=nums[j-1]
#             nums[j-1]=t
#             j = j - 1

#     return nums


# print(insertion_sort([5, 4, 3, 2, 1,8]))








# with optimize
# 1

def insertionsrt(nums):
    n=len(nums)
    count=0
    
    for i in range(1,n):
        j=i
        
        while j>0 and nums[j]<nums[j-1]:
            count=count+1
            t=nums[j]
            nums[j]=nums[j-1]
            nums[j-1]=t
            j=j-1
    print(count)
    
    
    return nums
print(insertionsrt([1,2,5,4,3]))        



# def insertion_sort(nums):
#     count = 0

#     for i in range(1, len(nums)):
#         key = nums[i]
#         j = i - 1

#         while j >=0 and nums[j] > key:
#             nums[j + 1] = nums[j]
#             j -= 1
#             count += 1

#         nums[j + 1] = key

#     print(count)
#     return nums

# print(insertion_sort([5,4,3,2,1]))
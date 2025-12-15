from typing import List, Tuple

#Brute force method where i is is compared by each of the numbers in the list so time complexity of O(n^2)
nums = [-5, -2, 3, 4, 6]
target = 7
def pair_sum_sorted(nums: List[int], target: int) -> List[int]:
    # n = len(nums)
    # for i in range(n):
    #     for j in range(i+1,n):
    #         if nums[i] + nums[j] == target:
    #             #print(i,j)
    #             return [i,j]
    # #print(i,j)
    # return []
#Implementing the optimal solution
    n = len(nums)
    left = 0
    right = len(nums) - 1

    while left < right:
        if nums[left] + nums[right] < target:
            left = left + 1
        elif nums[left] + nums[right] > target:
            right = right - 1
        else:
            return [left,right]
    return []

"""
How to write my own test cases:
We build list of test using certain format
(nums,target,expected_indices)
(array,int,array)

"""


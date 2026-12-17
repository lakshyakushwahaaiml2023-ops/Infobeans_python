'''Q1. Array Problem – Find the Longest Subarray with a Given Sum (20 Marks)
You are given an array of positive integers and a target sum K.

Write a Python program to find the length of the longest contiguous subarray whose sum is equal to the given target sum.

Input:
arr = [1, 2, 3, 1, 1, 1, 1, 2, 3]k = 5


Expected Output:
Longest subarray length: 4
'''

def longest_subarray(arr, target):
    cur_sum = 0
    max_len = 0
    left = 0
    for right in range(len(arr)):
        while cur_sum > target:
            cur_sum -= arr[left]
            left += 1

        if cur_sum == target and ((right - left + 1) > max_len):
            max_len = right - left 
            
        cur_sum += arr[right]
        
        
            
    return max_len
        


arr = [1, 2, 3, 1, 1, 1, 1, 2, 3]
k = 8

print(longest_subarray(arr, k))

def remove_element(nums, val):
    k = 0
    
    for i in range(len(nums)):
        if nums[i] != val:
            nums[k] = nums[i]
            k += 1
    
    return k

# Example
nums = [3, 2, 2, 3, 4, 3]
val = 3

length = remove_element(nums, val)

print("New length:", length)
print("Updated list:", nums[:length])

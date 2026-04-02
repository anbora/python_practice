def product_except_self(nums):
    n = len(nums)

    # Create an output array initialized to 1
    result = [1] * n

    # Compute prefix product in result array
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix = prefix*nums[i]

    # Compute suffix product and multiply with prefix
    suffix = 1
    for i in range(n-1,-1,-1):
        result[i] = result[i]*suffix
        suffix = suffix*nums[i]

    return result


# Example usage
nums = [1, 2, 3, 4]
print(product_except_self(nums))  # Output: [24, 12, 8, 6]

def second_largest(nums):
    largest = None
    second = None

    for num in nums:
        if largest is None or num > largest:
            second = largest
            largest = num
        elif num != largest and (second is None or num > second):
            second = num

    return second


assert second_largest([]) is None
assert second_largest([5]) is None
assert second_largest([5, 5]) is None
assert second_largest([5, 5, 3]) == 3
assert second_largest([-1, -5]) == -5
print("All tests passed")
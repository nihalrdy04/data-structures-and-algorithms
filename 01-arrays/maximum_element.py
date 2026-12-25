"""
Problem: Find the maximum element in an array.

Approach: Linear traversal.
Time Complexity: O(n)
Space Complexity: O(1)
"""


def find_maximum(arr):
    if not arr:
        raise ValueError("Array cannot be empty")

    maximum = arr[0]

    for num in arr:
        if num > maximum:
            maximum = num

    return maximum


if __name__ == "__main__":
    print(find_maximum([10, 25, 5, 40, 15]))

    assert find_maximum([1, 2, 3]) == 3
    assert find_maximum([-5, -2, -8]) == -2
    assert find_maximum([7]) == 7

    print("All test cases passed!")
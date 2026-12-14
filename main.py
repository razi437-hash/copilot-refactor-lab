# Refactored bubble_sort implementation
# A basic implementation of the bubble sort algorithm.

def bubble_sort(numbers):
    """Return a sorted copy of numbers in ascending order.

    Args:
        numbers: A list of comparable numeric values.

    Returns:
        A new list containing the values sorted in ascending order.

    Example:
        >>> bubble_sort([3, 1, 2])
        [1, 2, 3]
    """
    arr = numbers.copy()

    for i in range(len(arr)):
        swapped = False

        for j in range(0, len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


# Simplified sum_of_squares implementation
def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of each number squared.

    Example:
        >>> sum_of_squares([1, 2, 3])
        14
    """
    return sum(n * n for n in numbers)

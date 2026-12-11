def bubble_sort(numbers):
    # This function has been refactored.
    """Sort a list of numbers in ascending order using bubble sort."""
    for i in range(len(numbers) - 1):
        swapped = False

        for j in range(len(numbers) - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True

        if not swapped:
            break

    return numbers


def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number squared.
    """
    return sum(n * n for n in numbers)


if __name__ == "__main__":
    values = [64, 34, 25, 12, 22, 11, 90]
    print(bubble_sort(values))

# Python code to sort a list descendingly using Merge Sort
def mergeSort(lst):
    n = len(lst)
    # base case: a list of zero or one elements is already sorted
    if n <= 1:
        return lst

    # split the list into two halves and sort them recursively
    mid = n // 2
    left = mergeSort(lst[:mid])
    right = mergeSort(lst[mid:])

    # merge the two sorted halves descendingly
    return merge(left, right)


# merge two ascending... descending-sorted lists into one descending-sorted list
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] >= right[j]:      # '>' in the ascending version -> '>=' for descending
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# --- Driver code ---
if __name__ == "__main__":
    print(mergeSort([5, 1, 4, 2, 8]))   # [8, 5, 4, 2, 1]
    print(mergeSort([38, 27, 43, 3, 9, 82, 10]))  # [82, 43, 38, 27, 10, 9, 3]

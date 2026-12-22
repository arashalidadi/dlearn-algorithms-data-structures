# Python code to implement an optimized version of Bubble Sort
def bubbleSort(lst):
    n = len(lst)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
                swapped = True
        # if in a whole pass no swap happened,
        # the list is already sorted -> stop early
        if not swapped:
            break
    return lst


# --- Driver code ---
if __name__ == "__main__":
    print(bubbleSort([5, 1, 4, 2, 8]))      # [1, 2, 4, 5, 8]
    print(bubbleSort([1, 2, 3, 4, 5]))      # already sorted -> only one pass
    print(bubbleSort([9, 7, 5, 3, 1]))      # [1, 3, 5, 7, 9]

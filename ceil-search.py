# Function to get ceiling of x in list L
def ceilSearch(L, x):
    low, high = 0, len(L) - 1

    # binary search for x in the ascending list
    while low <= high:
        mid = (low + high) // 2
        if L[mid] == x:
            return L[mid]        # x itself is its ceiling
        elif L[mid] < x:
            low = mid + 1
        else:
            high = mid - 1

    # after the loop, 'low' points to the first element
    # greater than x; if it exists, it is the ceiling
    if low < len(L):
        return L[low]

    return -1 # ceiling does not exists


# --- Driver code ---
if __name__ == "__main__":
    L = [1, 2, 8, 10, 10, 12, 19]
    for x in [0, 1, 5, 20]:
        print(f"ceiling {x} in L = {ceilSearch(L, x)}")

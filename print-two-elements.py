# Python program to find the missing and repeating elements
# in a list that should contain the numbers 1 to n

def printTwoElements(L):
    n = len(L)

    # count[i] holds how many times number i appears in L
    count = [0] * (n + 1)
    for item in L:
        count[item] += 1

    repeating = -1
    missing = -1
    for i in range(1, n + 1):
        if count[i] == 2:
            repeating = i
        elif count[i] == 0:
            missing = i

    print("The repeating element is", repeating)
    print("And the missing element is", missing)


# --- Driver code ---
if __name__ == "__main__":
    printTwoElements([3, 1, 3])           # Missing = 2, Repeating = 3
    printTwoElements([4, 3, 6, 2, 1, 1])  # Missing = 5, Repeating = 1

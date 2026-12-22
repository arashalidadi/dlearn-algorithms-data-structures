# Python code to reverse a stack using queue
from collections import deque

def reverse(stack):
    queue = deque()

    # Pop every item of the stack and enqueue it.
    # Because of LIFO order, the top of the stack
    # goes to the front of the queue first.
    while stack:
        queue.append(stack.pop())

    # Dequeue items one by one and push them back
    # onto the stack; the queue (FIFO) reverses them.
    while queue:
        stack.append(queue.popleft())

    return stack


# --- Driver code ---
if __name__ == "__main__":
    # stack content from top to bottom: 1, 2, 3, 4
    # (the last item of the list is the top of the stack)
    stack = [1, 2, 3, 4]
    stack = reverse(stack)
    print("Stack content from top to bottom:")
    print(*stack)  # expected: 4 3 2 1

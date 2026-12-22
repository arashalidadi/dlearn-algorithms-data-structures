# Python program for implementation of queue

# import maxsize from sys module
# Used to return -infinite when queue is empty
from sys import maxsize

# Function to create a queue. It initializes size of queue as 0
def createQueue():
    queue = []
    return queue

# Queue is empty when queue size is 0
def isEmpty(queue):
    return len(queue) == 0

# Function to add an item to queue. It increases size by 1
def enqueue(queue, item):
    queue.append(item)
    print(item + " enqueued ")

# Function to remove an item from queue. It decreases size by 1
def dequeue(queue):
    if (isEmpty(queue)):
        return str(-maxsize - 1) # return minus infinite
    return queue.pop(0)

# Function to return the head of queue without removing it
def front(queue):
    if (isEmpty(queue)):
        return str(-maxsize - 1) # return minus infinite
    return queue[0]

# Function to return the tail of queue without removing it
def rear(queue):
    if (isEmpty(queue)):
        return str(-maxsize - 1) # return minus infinite
    return queue[len(queue) - 1]


# --- Driver code ---
if __name__ == "__main__":
    queue = createQueue()
    enqueue(queue, str(10))
    enqueue(queue, str(20))
    enqueue(queue, str(30))
    print(dequeue(queue) + " dequeued from queue")
    print("Front item is : " + front(queue))
    print("Rear item is : " + rear(queue))

from collections import deque

q = deque()

def enqueue(x):
    q.append(x)

def dequeue():
    if not q:
        print("Queue is empty")
    else:
        return q.popleft()

enqueue(10)
enqueue(20)

print(dequeue())
print(dequeue())
print(dequeue())
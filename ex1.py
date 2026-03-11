#Reverse the first 3 elements

def reverse_first_three(queue):
    if len(queue) < 3:
        return queue
    
    stack = []
    # 1. Take 3 from front of queue, push to stack
    for _ in range(3):
        stack.append(queue.pop(0))
    
    # 2. Pop from stack, put back to front of queue
    while stack:
        queue.insert(0, stack.pop())
        
    return queue

# Example: [1, 2, 3, 4, 5] -> [3, 2, 1, 4, 5]
print(reverse_first_three([1, 2, 3, 4, 5]))
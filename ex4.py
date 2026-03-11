# Find Minimum Value
def find_min(stack):
    if not stack:
        print("Stack is empty")
        return None
    
    print("Minimum value:", min(stack))

find_min([5, 2, 9, 1, 7])
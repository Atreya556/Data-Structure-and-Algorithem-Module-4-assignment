#Undo Last N Actions

def undo_actions(stack, n):
    undone = []
    # Perform 'n' undos, but don't exceed stack size
    for _ in range(min(n, len(stack))):
        undone.append(stack.pop())
        
    print("Undone:", undone)
    print("Left in stack:", stack)

# Example: ["open", "edit", "save", "close"], n = 2
undo_actions(["open", "edit", "save", "close"], 2)
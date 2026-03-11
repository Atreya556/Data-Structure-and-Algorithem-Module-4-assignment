#Round-Robin Processing

def round_robin(tasks):
    finished = []
    # tasks is a list of [name, time]
    while tasks:
        name, time = tasks.pop(0)
        
        # Give it 2 units of work
        work_done = 2
        remaining_time = time - work_done
        
        if remaining_time > 0:
            tasks.append((name, remaining_time)) # Back to the end
        else:
            finished.append(name) # Task completed
            
    return finished

# Example: [("A", 3), ("B", 6), ("C", 1)] -> ["C", "A", "B"]
print("Completion Order:", round_robin([("A", 3), ("B", 6), ("C", 1)]))
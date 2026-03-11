#Rolling Queue (Limit 5)
def rolling_queue():
    q = []
    while True:
        val = input("Enter a number (or press Enter to stop): ")
        if val == "":
            break
        
        q.append(int(val))
        
        # If queue grows beyond 5, remove the oldest (front)
        if len(q) > 5:
            q.pop(0)
            
    print("Final Queue:", q)

# rolling_queue() # Uncomment to run
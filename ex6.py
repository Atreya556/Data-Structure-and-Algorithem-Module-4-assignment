#Simplify Unix Path

def simplify_path(path):
    stack = []
    parts = path.split("/")
    
    for part in parts:
        if part == "..":
            if stack:
                stack.pop() # Go back one folder
        elif part == "." or part == "":
            continue # Stay here or skip extra slashes
        else:
            stack.append(part) # It's a folder name
            
    return "/" + "/".join(stack)

# Example: "/home//user/.././docs" -> "/home/docs"
print("Simplified Path:", simplify_path("/home//user/.././docs"))
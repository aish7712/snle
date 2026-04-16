def read_file_lines(path):
    try:
        file = open(path, "r")
        lines = file.readlines()
        file.close()
        return lines
    except:
        print("Error reading file")
        return []


def print_line():
    print("-" * 40)


def format_path(path):
    # converts ['A', 'B', 'C'] -> A -> B -> C
    if not path:
        return "No path"
    
    result = ""
    for i in range(len(path)):
        result += path[i]
        if i != len(path) - 1:
            result += " -> "
    
    return result
def load_log(path: str):
    lines = []
    try:
        with open(path, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("File not found")
    print(lines)

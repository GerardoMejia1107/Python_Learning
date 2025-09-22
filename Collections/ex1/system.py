def load_log(path: str) -> list[str]:
    lines = []
    try:
        with open(path, "r") as file:
            lines = file.readlines()
            lines  = [x.strip() for x in lines]
    except FileNotFoundError:
        print("File not found")
    return lines

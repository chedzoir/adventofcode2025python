"""Module providing useful helper functions"""

def load_content(day, trim_row = True) :
    """Load puzzle data for the day requested"""
    filename = f"./data/day{day}.txt"

    print(f"Loading from {filename}") 
    with open(filename, "r", encoding="utf8") as f:
        if (trim_row):
            return list(map(lambda a : a.strip(), f.readlines()))
        else:
            return list(f.readlines())
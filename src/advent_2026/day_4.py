INPUT4 = open("input_4.txt", "r").read().split("\n")[:-1]

def format_input (barcode: str):
    new_list = []

    for c in barcode:
        if c != "?":
            new_list.append(c)

    return new_list

def combos (sets: list[str]):
    pass

def best_case (sets: list[list][str]):
    pass

def problem4 (barcodes: str):
    cost = 0
    
    for instr in barcodes:
        algo = len(best_case(combos(instr)))
        cost += algo

    return cost
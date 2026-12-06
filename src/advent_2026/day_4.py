INPUT4 = ["".join(open("input_4.txt", "r").read().split("\n")[:-1])]

def unique_chars (barcode: str):
    new_list = []

    for c in barcode:
        if c != "?" and c not in new_list:
            new_list.append(c)

    return new_list

def empty_list (l: int) -> list[str]:
    it = []

    for num in range(l):
        it.append("?")

    return it

def determine_cost (barcodes: list[str]) -> int:
    cost = 0
    comp = []

    for barcode in barcodes:
        uniq = unique_chars(barcode)
        
        if len(uniq) == 1 or len(uniq) == 0:
            cost += 1
        else:
            
            for i in range(len(uniq), len(barcode) + 1):
                comp = empty_list(i)
                found = True
                counter = 0
                
                for c in barcode:
                    #print(f"seaching index : {counter%i} of comp\ncomparing {c} to {comp[counter%i]} at {counter} of {len(barcode)}\ncomp list = {comp}")

                    if c == comp[counter%i]:
                        #print("they are the same\n\n")
                        counter += 1
                        continue
                    if c != comp[counter%i]:
                        if c == "?": 
                            counter += 1
                            continue
                        elif comp[counter%i] == "?":
                            #print(f"setting {comp[counter%i]} to {c}")
                            comp[counter%i] = c
                            counter += 1
                            continue
                        else:
                            #print("not equal\n\n")
                            counter += 1
                            found = False
                
                if found == True:
                    cost += len(comp)
                    found = False
                    break


    return cost

"""
def prfindounique characters, not '?'
    b if length == 0 or uniq chars == 1 return 1
    # for i in range(len(barcode)):
    #     perms = itertools.permutations(uniq, len(uniq) + 1)
    #     for perm in perms:
    #.        some way to check matchinglem4 (barcodes: str):
    cost = 0
    # 
    cost = 0
    # 
    for instr in barcodes:
        algo = len(best_case(combos(instr)))
        cost +=

# barcode -> unique characters -> min length
# ??b????? -> b -> 1
# ??bg?v?? -> bgv -> 3
# [g, _, b
# [_, v, b, g]
# ? ? b g ? v ? ?

# o??v???y -> 3
# o, _, _
# o ? ? v DOES NOT WORK... move on to 4
# o, _, _, v
# o ? ? v ? ? ? y DOES NOT WORK... move on to 5
# o, _, y, v, _
# o ? ? v ? ? ? y
# KROW ETON SEOD ... v ? g b ? ? 

    return cost

    """

example = ["o??v???y", "??g???"]
print(determine_cost(INPUT4))

# print(empty_list(3))

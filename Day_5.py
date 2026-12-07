import itertools

testinput = ["9", "*9", "/2", "1->9", "oct", "bksp"]

INPUT5 = open("input_5.txt", "r").read()[1:-2].split("] [")


def operation (instructions) -> int:
    value = 0

    for instr in instructions:

        if "/" in instr:
            value = value // int(instr.strip("/"))
        elif "*" in instr:
            if value * int(instr.strip("*")) > 9999: continue
            value *= int(instr.strip("*"))
        elif "oct" == instr:
            if int(str(oct(value))[2:]) > 9999: continue
            value = int(str(oct(value))[2:])
        elif "bksp" == instr:
            if value > 10: value = int(str(value)[:-1])
            else: 
                value += 0
                continue
        elif "->" in instr:
            front = instr[:1]
            back = instr[-1:]
            new_str = ""
            for digit in str(value):
                if digit == front:
                    new_str += back
                else:
                    new_str += str(digit)
            if int(new_str) > 9999: continue
            value = int(new_str)
        else:
            if value == 0: value = int(instr)
            else: 
                if int(str(value) + str(instr)) > 9999: continue
                value = int(str(value) + str(instr))

    return value

def operation_machine (value: int, operators: list[str]) -> set[int]:
    total_values = set()

    for op in operators:
        
        if "/" in op:
            total_values.add(value // int(op.strip("/")))
        elif "*" in op:
            if value * int(op.strip("*")) > 9999: continue
            total_values.add(value * int(op.strip("*")))
        elif "oct" == op:
            if int(str(oct(value))[2:]) > 9999: continue
            total_values.add(int(str(oct(value))[2:]))
        elif "bksp" == op:
            if value > 10: total_values.add(int(str(value)[:-1]))
        elif "->" in op:
            front = op[:1]
            back = op[-1:]
            new_str = ""
            for digit in str(value):
                if digit == front:
                    new_str += back
                else:
                    new_str += str(digit)
            if int(new_str) > 9999: continue
            total_values.add(int(new_str))
        else:
            if value == 0: total_values.add(int(op))
            else: 
                if int(str(value) + str(op)) > 9999: continue
                total_values.add(int(str(value) + str(op)))
    
    return total_values

def mircowave (instructions: list[str]) -> int:
    master_list = set()

    for i in range(1, 10):
        for combi in itertools.combinations_with_replacement(instructions, i):
            for permi in itertools.permutations(combi, i):
                #print(permi)
                poss = operation(permi)
                master_list.add(poss)

    """    for instr in instructions:
        poss = operation([instr])
        if poss not in master_list: master_list.append(poss)"""

    
    return sum(master_list)



def joeys_mircowave (instructions: list[str]) -> int:
    master_set = set()
    current_set = set()
    next_set = set()
    prev_len = 0
    current_set.add(0)

    while True:
        
        for num_c in current_set:
            poss_c = operation_machine(num_c, instructions)
            if poss_c not in master_set: next_set = next_set.union(poss_c)
            master_set = master_set.union(poss_c)

        if len(next_set) == prev_len: break
        else: prev_len = len(next_set)
        
        current_set = next_set.copy()
        
        
    return sum(master_set)

if __name__ == '__main__':
    #print(list(itertools.permutations(INPUT5, 2)))
    #print(mircowave(testinput))
    #print(str(oct(123))[2:])

    print(joeys_mircowave(INPUT5))

"""
master set = {}
set1 = {}
set2 = {}
for each number in set1
    apply each operator
    add new number to master set and set2 unless in both
    once iteration of set1 is done
        iterate through set2
        add new numbers to set1 and master set
        once iteration of set2 done, reitereate through set1
    

    
"""

"""
test 1
for each value in range 1 to 9999
0
9
99
999
9999

0
9
81
99
729
819
999
8199
7299
7371
9999

0
9
99
999
99*9
81
819
729

"""

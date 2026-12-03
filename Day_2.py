INPUT = open("input_2.txt", "r").read().strip()


basic = ["r", "o", "y", "g", "b", "v"]

def test2a():
    test_script = [["roygbv", 11], ["vbgyor", 30], ["vvvvvv", 35]]
    for test in test_script:
        temp = problem_2a(test[0])
        if temp != test[1]:
            print(f"FAIL... your answer was {temp}, but should have been {test[1]}")
        else:
            print("SUCCESS")

def test2b():
    test_script = [["vrvbvg", 33], ["groovyyoyo", 55], ["roygbvroygbvroygbv", 103]]
    for test in test_script:
        temp = problem_2b(test[0])
        if temp != test[1]:
            print(f"FAIL... your answer was {temp}, but should have been {test[1]}")
        else:
            print("SUCCESS")

def sort_chars (chars: str):
    t1, t2, t3, t4, t5, t6 = [], [], [], [], [], []
    for char in chars:
        match char:
            case "r":
                t1.append(char)
            case "o":
                t2.append(char)
            case "y":
                t3.append(char)
            case "g":
                t4.append(char)
            case "b":
                t5.append(char)
            case "v":
                t6.append(char)
            case _:
                print(f"ERROR: \"{char}\" is NOT a valid color")
    return t1 + t6 + t5 + t4 + t3 + t2

def rearrange (input: list, index: int):
    temp1 = []
    temp2 = []
    counter = 0
    for sub_item in input:
        if counter <= index:
            temp2.append(sub_item)
        else:
            temp1.append(sub_item)
        counter += 1
    return temp1 + temp2

def problem_2a (directions: str):
    basic = ["o", "y", "g", "b", "v", "r"]
    current_posit = 0

    for char in directions:
        current_posit += (basic.index(char) + 1)
        basic = rearrange(basic, basic.index(char))
    
    return current_posit

def problem_2b (directions: str):
    return problem_2a(sort_chars(directions))

# print(rearrange(basic, 3))
# test2a()
# test2b()
# print(INPUT)
# print(problem_2a(INPUT))
print(problem_2b(INPUT))

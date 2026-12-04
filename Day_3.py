INPUT = open("input_3.txt", "r").read().split("\n")[:-1]

def test3a():
    correct = 0
    test_null = [".....",".....",".....",".....","....."]
    test_input1 = [["#...#", ".....", ".....", ".....", "#...#"], [".#..#", ".....", ".....", ".#..#", "....."], [".....", ".....", ".##..", ".##..", "....."], ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]]
    test_input2 = [["#..#", ".##.", ".##.", "#..#"], ["#...#", ".....", "..#.#", ".....", "#.#.#"], ["#...#..", ".......", "..#...#", ".......", "#...#..", ".......", "..#...#"], [".##..", ".##.#", ".....", "#.##.", "..##."]]
    test_input5 = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]
    test_input30 = ["#####", "#####", "#####", "#####", "#####"]
    counter = 0
    
    if problem3(test_null) != 0:
        print(f"ERROR: The correct answer was 0")
    else:
        print(f"SUCCESS: 1 / 1")
        correct += 1
    
    for input in test_input1:
        answer = problem3(input)
        if answer != 1:
            print(f"ERROR: The correct answer was 1, but you got {answer}")
        else:
            counter += 1
            print(f"SUCCESS: {counter} / 4")
    
    correct += counter
    counter = 0

    for input in test_input2:
        answer = problem3(input)
        if problem3(input) != 2:
            print(f"ERROR: The correct answer was 2, but you got {answer}")
        else:
            print(f"SUCCESS: {counter} / 4")
        counter += 1
    
    correct += counter
    
    if problem3(test_input5) != 5:
        print(f"ERROR: The correct answer was 5, but you got {problem3(test_input5)}")
    else:
        print(f"SUCCESS: 1 / 1")
        correct += 1
    
    if problem3(test_input30) != 30:
        print(f"ERROR: The correct answer was 30, but you got {problem3(test_input30)}")
    else:
        print(f"SUCCESS: 1 / 1")
        correct += 1

    print(f"You got {correct} out of 11 correct.")

def test3b():

    correct = 0
    test_null = [".....",".....",".....",".....","....."]
    test_input1 = [["#...#", ".....", ".....", ".....", "#...#"], [".#...", "....#", ".....", "#.....", "...#."], ["..#..", ".....", "#...#", ".....", "..#.."], ["....#..", ".......", "#......", ".......", "......#", ".......", "..#...."]]
    test_input6 = [["#..#..#", ".......", ".......", "#..#..#", ".......", ".......", "#..#..#"], ["..#....", "....#..", ".#....#", "...#...", "#....#.", "..#....", "....#.."]]
    test_input5 = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]
    test_input196 = ["#######", "#######", "#######", "#######", "#######", "#######", "#######"]
    counter = 0
    
    if problem3(test_null) != 0:
        print(f"ERROR: The correct answer was 0")
    else:
        print(f"SUCCESS: 1 / 1")
        correct += 1
    
    for input in test_input1:
        answer = problem3(input)
        if answer != 1:
            print(f"ERROR: The correct answer was 1, but you got {answer}")
        else:
            counter += 1
            print(f"SUCCESS: {counter} / 4")
    
    correct += counter
    counter = 0
    
    for input in test_input6:
        answer = problem3(input)
        if problem3(input) != 6:
            print(f"ERROR: The correct answer was 6, but you got {answer}")
        else:
            print(f"SUCCESS: {counter} / 4")
        counter += 1
    
    correct += counter
    
    if problem3(test_input5) != 5:
        print(f"ERROR: The correct answer was 5, but you got {problem3(test_input5)}")
    else:
        print(f"SUCCESS: 1 / 1")
        correct += 1
    
    if problem3(test_input196) != 196:
        print(f"ERROR: The correct answer was 196, but you got {problem3(test_input196)}")
    else:
        print(f"SUCCESS: 1 / 1")
        correct += 1
    
    print(f"You got {correct} out of 11 correct.")

def rotation_theorems (x: int, y: int, size: int, input: list[list[str]], grid: list[int]):
    a, b = grid[0], grid[1]
    
    if a + x + y + 1 > size or b + y - x + 1 > size:
        # x + y cannot be larger than the actual width of the container
        # also covers bottom right bounds
# print(f"failed t1: {a}, {b}, {x}, {y}, {size}")
        return False

    if a + y > size or b - x < 0:
        # covers bottom left bounds
# print(f"failed t2: {a}, {b}, {x}, {y}")
        return False

    if input[a + x + y][b + y - x] == "#":
        # if the bottom right is a #
# print("bottom right exists")
        if input[a + y][b - x] == "#":
            # if the bottom left is a #
            return True

# print("fell through")
    
    return False

def std_square_counter (input: list[list[str]], grid: list[int]):
    count = 0
    posit = 0
    row = input[grid[0]][grid[1]:]

    for x in row: 
        if posit != 0 and (posit + grid[0]) <= (len(input) - 1) and x == "#" and input[grid[0] + posit][grid[1]] == "#" and input[grid[0] + posit][grid[1] + posit] == "#": count += 1
        posit += 1

    return count

def problem3 (input: list[list[str]], rotation: bool = True):
    total_squares = 0
    curr_row = 0
    coords = [0, 0]

    for row in input:
        if curr_row > len(input) - 2:
            break
        else:
            for x in row:
                if x == "#": total_squares += std_square_counter(input, coords) + rotation_counter(input, coords)
                coords[1] += 1
            coords = [coords[0] + 1, 0]
        curr_row += 1

    return total_squares


def rotation_counter (input: list[list[str]], grid: list[int]):
    # so the patter in these square rotations is the grids. for instance, if the rotated boi's next corner is four right and 2 down,
    # then you can assume the next one is four down and two left, and the next four left and two up, then two up and four right takes you back to the start
    # in a sense, here are the moves to check: start coord is [0, 2], [+2, +4], [+4, -2], [-2, -4]
    # next factor: squares rotate 90 degrees before repeating themselves
    # last initial noticed factor: if a square starts closer to one side or the other, the max size is less than the length of the row its on
    # ie: in a 7 by 7 area, the largest square is 3 x 3 starting at index [0, 3]
    # in that case a square starting at index [0, 2] or [0, 4] is 2 x 2
    # ALSO, odd vs even dimensions makes this more complicated for size
    count = 0
    s = len(input)
    x = 1
    y = 1

    # makes a "mini" version of the input to search for "#"s, and only looks down and right of of the spot
    # + 1 to each cutoff because we already have a function to look for regular squares
    mini_input = input[(grid[0] + 1):]
    i = 0
    for l in mini_input:
        mini_input[i] = l[(grid[1] + 1):]
        i += 1

    for row in mini_input:
        for char in row:
            if char == "#":
                if rotation_theorems(x, y, s, input, grid):
                    count += 1
                else:
# print(f"\nmini input = {mini_input}\ninput = {input}")
                    pass
            y += 1
        x += 1
        y = 1

    return count
"""
input = [[1, 2, 3, 4, 5], 
         [4, 5, 6, 7, 8], 
         [7, 8, 9, 10, 11],
         [11, 12, 13, 14, 15],
         [4, 3, 2, 1, 0]]

grid = [1, 2]

mini_input = input[(grid[0] + 1):]
i = 0
for l in mini_input:
    mini_input[i] = l[(grid[1] + 1):-1]
    i += 1

print(mini_input)
"""


# print(len(INPUT))
# print(len(INPUT[0]))
# test3b()
print(problem3(INPUT))
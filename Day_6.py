INPUT6 = open("input_6.txt", "r").read().split("\n")[:-1]


"""
an interesting idea: stalin method
if a node is starving, then it dies...
in other words, the input is resorted so that each node displays all its connections
for instance; if a-b,c and d-a, then a-b, c, d
once we've done that, kill everything with one connection, or if none have one, kill everything with two connections
working this out on paper should find the middle case without having to create a graph per se
"""

def stalin_sort(proletariats: dict):

    the_people = proletariats.copy()
    weakest_link = 1

    while(True):
        obituary = []

        if len(the_people) == 1: 
            for last in the_people.keys(): return last

        if len(the_people) == 0: return "you killed them all"
        
        for proletariat in the_people.keys():
            if len(proletariats[proletariat]) == weakest_link:
                obituary.append(proletariat)
        
        for poor_soul in obituary:
            the_people.pop(poor_soul)

        if len(obituary) > 0:
            for dead in obituary:
                for survivor in the_people.keys():
                    if dead in the_people[survivor]:
                        the_people[survivor].remove(dead)
            weakest_link = 1

        else: weakest_link += 1        

def reiterate (initial: list[str]) -> dict:
    reiterated_dict = {}

    for powerline in initial:
        key = int(powerline.partition("-")[0])
        edges = set(map(int, powerline.partition("-")[2].split(",")))        

        if key not in reiterated_dict.keys(): reiterated_dict[key] = edges
        else: reiterated_dict[key] = reiterated_dict[key].union(edges)

        for edge in edges:

            if edge not in reiterated_dict.keys(): reiterated_dict[edge] = {key}
            else: reiterated_dict[edge].add(key)

                    
    return reiterated_dict

def find_depth (graph: dict, start: int, goal: int) -> int:

    search_dic = {start: (0, False)}
    intermediate_dic = {}

    while True:

        for id in search_dic.keys():
            if id == goal: return search_dic[id][0]
            if search_dic[id][1] == False:
                for edge in graph[id]:
                    if edge in search_dic.keys():
                        if search_dic[edge][0] > (search_dic[id][0] + 1): 
                            intermediate_dic[edge] = (search_dic[id][0] + 1, False)
                    else:
                        if edge in intermediate_dic.keys():
                            if intermediate_dic[edge][0] > (search_dic[id][0] + 1): 
                                intermediate_dic[edge] = (search_dic[id][0] + 1, False)
                        else:   
                            intermediate_dic[edge] = (search_dic[id][0] + 1, False)             

            search_dic[id] = (search_dic[id][0], True)
        
        for id in intermediate_dic.keys():
            search_dic[id] = intermediate_dic[id]

        intermediate_dic.clear()

def find_id_from_depth (graph: dict, start: int, depth: int) -> set[int]:

    poss_set = set()
    queue = [start]
    visited = []
    transfer_queue = []
    level = 0

    while True:
        if level < depth - 1:
            for node in queue:
                for branch in graph[node]:
                    if branch not in transfer_queue and branch not in visited:
                        transfer_queue.append(branch)
                visited.append(node)
            queue.clear()
            queue = transfer_queue.copy()
            transfer_queue.clear()
            level += 1
        else:
            for node in queue:
                for branch in graph[node]:
                    if branch not in visited:
                        poss_set.add(branch)
            break
    
    return poss_set

def find_d4 (graph: dict, d1: int, start1: int, d2: int, start2: int, d3: int, start3: int) -> int:
    set1 = find_id_from_depth(graph, start1, d1)
    set2 = find_id_from_depth(graph, start2, d2)
    set3 = find_id_from_depth(graph, start3, d3)

    for s1 in set1:
        for s2 in set2:
            if s1 == s2:
                for s3 in set3:
                    if s3 == s1 == s2:
                        return s1


def triangulate (graph: dict, end: int) -> list[int]:
    d1 = find_depth(graph, 1, end)
    d2 = find_depth(graph, 2, end)
    d3 = find_depth(graph, 3, end)
    d4 = find_depth(graph, 958, end)
    
    coord1 = [47,30]
    coord2 = [29,59]
    coord3 = [56,35]
    coord4 = [20,33]

    options1, options2, options3, options4 = [], [], [], []
    hopefully_just_one_answer = []

    for x in range(0, d1 + 1):
        options1.append((coord1[0] + x, coord1[1] + (d1 - x)))
        options1.append((coord1[0] - x, coord1[1] + (d1 - x)))
        options1.append((coord1[0] + x, coord1[1] - (d1 - x)))
        options1.append((coord1[0] - x, coord1[1] - (d1 - x)))

    for x in range(0, d2 + 1):
        options2.append((coord2[0] + x, coord2[1] + (d2 - x)))
        options2.append((coord2[0] - x, coord2[1] + (d2 - x)))
        options2.append((coord2[0] + x, coord2[1] - (d2 - x)))
        options2.append((coord2[0] - x, coord2[1] - (d2 - x)))

    for x in range(0, d3 + 1):
        options3.append((coord3[0] + x, coord3[1] + (d3 - x)))
        options3.append((coord3[0] - x, coord3[1] + (d3 - x)))
        options3.append((coord3[0] + x, coord3[1] - (d3 - x)))
        options3.append((coord3[0] - x, coord3[1] - (d3 - x)))

    for x in range(0, d4 + 1):
        options4.append((coord4[0] + x, coord4[1] + (d4 - x)))
        options4.append((coord4[0] - x, coord4[1] + (d4 - x)))
        options4.append((coord4[0] + x, coord4[1] - (d4 - x)))
        options4.append((coord4[0] - x, coord4[1] - (d4 - x)))

    for l1 in options1:
        for l2 in options2:
            if l1 == l2:
                for l3 in options3:
                    if l2 == l3:
                        for l4 in options4:
                            if l3 == l4:
                                hopefully_just_one_answer.append(l1)

    return hopefully_just_one_answer


if __name__ == '__main__':
    test = "289-1533,1444,385,1287"
    example_test = ["7-8","6-9,8","1-4,6","5-7,6,2","9-2,4","3-1","8-3"]
    #print(stalin_sort(reiterate(INPUT6)))
    print(triangulate(reiterate(INPUT6), 2026))
    
    #print(find_d4(reiterate(INPUT6), 30, 1, 35, 2, 38, 3))


    #print(list(map(int, test.partition("-")[2].split(","))))
    #print(d[1])
    pass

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

if __name__ == '__main__':
    test = "289-1533,1444,385,1287"
    example_test = ["7-8","6-9,8","1-4,6","5-7,6,2","9-2,4","3-1","8-3"]
    print(stalin_sort(reiterate(INPUT6)))
    #print(list(map(int, test.partition("-")[2].split(","))))
    #print(d[1])
    pass

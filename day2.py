path = "./inputs/day2/"
test_file = "test_input"
real_input = "input"
input = path + real_input

COLORS = ["r", "o", "y", "g", "b", "v"]

def read_input():
    with open(input, "r", encoding="utf-8") as file:
        for line in file:
            return line.strip()

        return ""

def step1():
    line = read_input()
    distance = compute_distance(line)

    print("La réponse de l'étape 1 est :", distance)


def compute_distance(line: str) -> int:
    distance = 0
    previous_index = 0
    for color in line:
        next_index = COLORS.index(color) % len(COLORS)
        distance += (((next_index - previous_index) - 1) % len(COLORS)) + 1
        previous_index = next_index
    return distance


step1()

class Node:
    def __init__(self, color, next=None):
        self.color = color
        self.next = next

    def add_next(self, node):
        self.next = node

    def node_size(self):
        if self.next is None:
            return 0
        return 1 + self.next.node_size()

    def compute_distance(self, color, node_size, distance = 0):
        if self.color == color:
            if node_size == 0 or distance % node_size == 0:
                return node_size
            else:
                return distance

        if self.next is None:
            return distance

        distance+=1
        return self.next.compute_distance(color, node_size, distance)

    def sort(self, node):
        return self.compute_distance()

    def __str__(self) -> str:
        res = self.color
        node_next = self.next
        while node_next is not None:
            res += " -> " + node_next.color
            node_next = node_next.next
        return res

def build_color_nodes(color_set):
    node = Node(COLORS[0])
    current_node = node
    for color in COLORS[1::]:
        if color not in color_set:
            continue
        new_node = Node(color)
        current_node.add_next(new_node)
        current_node = new_node

    return node

def rearrange_colors(input: str, sorted_colors: list) -> str:
    rearranged_input = ""
    for color in sorted_colors:
        count = input.count(color)
        rearranged_input += color * count
    return rearranged_input


def build_set_input(input: str) -> list:
    set_color_input = []
    [set_color_input.append(color) for color in input if color not in set_color_input]
    return set_color_input


def step2():
    input = read_input()
    set_color_input = build_set_input(input)
    colors = build_color_nodes(set_color_input)
    colors_size = colors.node_size()
    sorted_colors = sorted(set_color_input, key=lambda c: colors.compute_distance(c, colors_size), reverse= True)

    rearranged_input = rearrange_colors(input, sorted_colors)
    print("La réponse de l'étape 2 est :", compute_distance(rearranged_input))

step2()
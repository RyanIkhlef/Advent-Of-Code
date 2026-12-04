input = "./inputs/day1/step1_input"

def read_input():
    with open(input, "r", encoding="utf-8") as file:
        lines = []
        for line in file:
            line = int(line)
            lines.append(line)
    return lines

def step1():
    id_list = read_input()
    id_set = set(id_list)

    top1_occur, top2_occur, top3_occur = 0,0,0
    top1_id, top2_id, top3_id = 0,0,0

    for id in id_set:
        occur = id_list.count(id)
        if occur > top1_occur:
            top1_occur,top2_occur,top3_occur = occur,top1_occur,top2_occur
            top1_id,top2_id,top3_id = id,top1_id,top2_id
        elif occur > top2_occur:
            top2_occur,top3_occur= occur,top2_occur
            top2_id,top3_id= id,top2_id
        elif occur > top3_occur:
            top3_occur = occur
            top3_id = id

    print("La réponse de l'étape 1 est :", top1_id * top2_id * top3_id)


step1()

def step2():
    id_list = read_input()
    id_set = set(id_list)

    top1_occur, top2_occur, top3_occur = None, None, None
    top1_id, top2_id, top3_id = 0,0,0

    for id in id_set:
        occur = id_list.count(id)
        if top1_occur is None:
            top1_occur = occur
            top1_id = id
        elif top2_occur is None:
            top2_occur = occur
            top2_id = id
        elif top3_occur is None:
            top3_occur = occur
            top3_id = id

        if occur < top1_occur:
            top1_occur,top2_occur,top3_occur = occur,top1_occur,top2_occur
            top1_id,top2_id,top3_id = id,top1_id,top2_id
        elif top2_occur is not None and occur < top2_occur:
            top2_occur,top3_occur= occur,top2_occur
            top2_id,top3_id= id,top2_id
        elif top3_occur is not None and occur < top3_occur:
            top3_occur = occur
            top3_id = id

    print("[DEBUG] : ", top1_occur, top2_occur, top3_occur)
    print("[DEBUG] : ", top1_id, top2_id, top3_id)
    print("La réponse de l'étape 2 est :", top1_id * top2_id * top3_id)


step2()
# Lab 04 Exercise 3: Tanks to Refill

def get_tanks_to_refill(tanks, capacity):
    quarter = capacity / 4
    tank_pos = []
    for i in range(len(tanks)):
        if tanks[i] < quarter:
            tank_pos.append(i)
    return tank_pos


# Lab 03 Exercise 5: Race Overtake Detector

def find_position(checkpoint_list, car_num):
    for i in range(len(checkpoint_list)):
        if checkpoint_list[i] == car_num:
            return i

def did_overtake(list1, list2, car1, car2):
    car1_pos = [find_position(list1, car1), find_position(list2, car1)]
    car2_pos = [find_position(list1, car2), find_position(list2, car2)]
    if car1_pos[0] > car2_pos[0] and car1_pos[1] < car2_pos[1]:
        return True
    else:
        return False
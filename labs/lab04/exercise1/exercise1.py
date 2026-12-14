# Lab 04 Exercise 1: Above the Class Average

def count_above_average(mark_list):
    if len(mark_list) == 0:
        return 0
    above_average = 0
    average = sum(mark_list) / len(mark_list)
    for i in mark_list:
        if i > average:
            above_average += 1
    return above_average
# Lab 04 Exercise 5: Unique Visitors
def count_unique_visitors(sat_list, sun_list):
    unique_visitors = []
    for i in sat_list:
        if i not in unique_visitors:
            unique_visitors.append(i)
    for i in sun_list:
        if i not in unique_visitors:
            unique_visitors.append(i)

    return len(unique_visitors)
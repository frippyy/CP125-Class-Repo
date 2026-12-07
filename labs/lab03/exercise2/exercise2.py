# Lab 03 Exercise 2: Subway Station Hop Counter

def find_station(station_list, station):
    for i in range(len(station_list)):
        a = station_list[i]
        if station_list[i] == station:
            return i
    return -1

def count_stops(station_list, start, end):
    start_pos = find_station(station_list, start)
    end_pos = find_station(station_list, end)

    if start_pos == -1 or end_pos == -1:
        return -1
    else:
        return end_pos - start_pos

stations = ["Central", "Marina", "Bukit", "Orchard", "Sentosa"]


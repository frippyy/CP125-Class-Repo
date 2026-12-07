# Lab 03 Exercise 2: Subway Station Hop Counter

def find_station(station, station_list):
    for i in range(len(station_list)):
        a = station_list[i]
        if station_list[i] == station:
            return i
    return -1

def count_stops(station_list, start, end):
    start_pos = find_station(start, station_list)
    end_pos = find_station(end, station_list)

    if start_pos == -1 or end_pos == -1:
        return -1
    else:
        return end_pos - start_pos

stations = ["Central", "Marina", "Bukit", "Orchard", "Sentosa"]

print(find_station("Central", stations))
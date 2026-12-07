# Lab 03 Exercise 3: Cinema Seat Finder
def has_adjacent_seats(seats):
    for i in range(len(seats) + 1, len(seats)):
        if seats[i-1] == 0 and seats[i] == 0:
            return True
    return False
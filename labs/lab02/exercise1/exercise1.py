# Lab 02 Exercise 1: Mall Parking

import math

def time_to_minutes(hour, minute):
    in_minutes = hour * 60 + minute
    return in_minutes

def calculate_minutes_parked(entry_minutes, exit_minutes):
    return exit_minutes - entry_minutes

def calculate_parking_fee(minutes_parked):
    if minutes_parked <= 15:
        return 0
    else:
        extra_hours = math.ceil((minutes_parked - 60) / 60)
        fee = 3 + extra_hours * 2
        if fee > 20:
            fee = 20
        return fee

def display_parking_fee(plate, minutes_parked, fee):
    print(f"{plate}: {minutes_parked} min, RM{fee:.2f}")

entry_minutes1 = time_to_minutes(8, 50)
exit_minutes1 = time_to_minutes(9, 2)
minutes_parked1 = calculate_minutes_parked(entry_minutes1, exit_minutes1)
fee1 = calculate_parking_fee(minutes_parked1)
display_parking_fee("WXY 1234", minutes_parked1, fee1)

entry_minutes2 = time_to_minutes(10, 0)
exit_minutes2 = time_to_minutes(12, 30)
minutes_parked2 = calculate_minutes_parked(entry_minutes2, exit_minutes2)
fee2 = calculate_parking_fee(minutes_parked2)
display_parking_fee("BKT 88", minutes_parked2, fee2)

entry_minutes3 = time_to_minutes(9, 15)
exit_minutes3 = time_to_minutes(20, 40)
minutes_parked3 = calculate_minutes_parked(entry_minutes3, exit_minutes3)
fee3 = calculate_parking_fee(minutes_parked3)
display_parking_fee("SAB 7701", minutes_parked3, fee3)



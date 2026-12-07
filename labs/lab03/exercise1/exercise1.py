# Lab 03 Exercise 1: Pixel Brightness Checker

def count_bright_spots(pixel):
    bright_spots = 0
    for i in range(1, len(pixel) - 1):
        if pixel[i] > pixel[i-1] and pixel[i] > pixel[i+1]:
            bright_spots += 1
    return bright_spots

pixel = [100, 200, 200, 150, 180, 160, 140]
print(count_bright_spots(pixel))
        
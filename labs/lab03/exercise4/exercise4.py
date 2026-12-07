# Lab 03 Exercise 4: Weather Trend Analyzer
def has_warming_trend(temps):
    for i in range(1, len(temps) - 1):
        if temps[i] > temps[i-1] and temps[i+1] > temps[i]:
            return True
    return False
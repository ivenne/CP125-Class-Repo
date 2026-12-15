# Lab 04 Exercise 1: Above the Class Average

def count_above_average (mark):
    above_average = []
    if len(mark) == 0 :
        return 0
    average = sum(mark) / len(mark)
    for item in mark: 
        if item > average:    
            above_average.append(item)        
    return len(above_average)
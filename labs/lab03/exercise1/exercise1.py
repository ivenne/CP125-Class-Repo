
def count_bright_spots (Pixels):
    count = 0
    for i in range (len(Pixels) - 1):
        if Pixels[i + 1] < Pixels[i] and Pixels[i] > Pixels[i - 1] :
            count += 1
    return count


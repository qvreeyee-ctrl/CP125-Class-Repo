# Lab 03 Exercise 1: Pixel Brightness Checker
#Pixels: [100, 120, 200, 150, 180, 160, 140]
#start stop step 

def count_bright_spots (pixel): #function 
    counter = 0
    for i in range (1, len(pixel) , -1) :
        if pixel[i] > pixel[i - 1] and pixel[i] > pixel[i + 1]:
            counter = counter + 1

    return count_bright_spots
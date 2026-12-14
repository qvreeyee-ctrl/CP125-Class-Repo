# Lab 03 Exercise 2: Subway Station Hop Counter
#key passenger want to know how many stops between two stations by name.

def find_station (stations, station_name) :
    for i in range (len(stations[i])): #tentukan range 
        if stations[i] == station_name : #jumpa ada , jadi return nilai
        return stations

    return -1 #ini kalau tidak jumpa ada station in between 

#takes the list of stations, a starting station and an ending station
# Kira beza perhentian, atau pulangkan -1 jika salah satu tiada

def count_stops (stations):
    start_index = find_station(stations, start_station)
    end_index = find_station(stations, end_station)

    if start_index == -1 or end_index == -1:
        return -1

    return abs(end_index - start_index)

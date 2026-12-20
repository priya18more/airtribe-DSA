def find_highest_altitude(gain):
    highest_altitude = 0
    current_altitude = 0
    for i in range(len(gain)):
        current_altitude += gain[i]
        highest_altitude = max(highest_altitude, current_altitude)
    return highest_altitude

gain = [-5, 1, 5, 0, -7]
print(find_highest_altitude(gain))
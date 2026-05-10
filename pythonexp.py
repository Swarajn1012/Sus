import numpy as np
c1 = np.array([1, 1, 1, 1])     #preassigned orthogonal code sequence for stations
c2 = np.array([1, -1, 1, -1])
c3 = np.array([1, 1, -1, -1])
c4 = np.array([1, -1, -1, 1])
print("Enter the data bits (use 1 or -1):")
d1 = int(input("Enter D1: "))
d2 = int(input("Enter D2: "))
d3 = int(input("Enter D3: "))
d4 = int(input("Enter D4: "))
r1 = d1 * c1    #scalar multiplication of data bit and code sequence of each station
r2 = d2 * c2
r3 = d3 * c3
r4 = d4 * c4
resultant_channel = r1 + r2 + r3 + r4   #as channel is common for all the stations, their amplitudes add up
print("Resultant Channel:", resultant_channel)
Channel = int(input("Enter the station to listen (C1=1, C2=2, C3=3, C4=4): "))
if Channel == 1:
    rc = c1
elif Channel == 2:
    rc = c2
elif Channel == 3:
    rc = c3
elif Channel == 4:
    rc = c4
else:
    print("Invalid channel selected!")
    exit()
res = np.dot(resultant_channel, rc)  #dot product of resultant channel sequence and the code sequence of 
data = res / len(rc)                 #station you want to listen to which is then divided by N to get data
print("Recovered Data Bit:", int(data))    #bit transmitted from that station 
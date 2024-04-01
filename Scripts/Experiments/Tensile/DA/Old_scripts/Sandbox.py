import csv 
import numpy as np
import matplotlib.pyplot as plt

# Define a function to read load data from the CSV file
def read_load_data_from_csv(csv_file):
    times = []
    loads = []
    with open(csv_file, 'r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip the header row
        for row in reader:
            times.append(float(row[0]))
            loads.append(float(row[7]))  # Assuming load is in the eighth column
    return times, loads

# Path to your CSV file containing load data
csv_file_path = '/home/alex/VirtualLab/Materials/EXP_Raw/Old/TiBA01.csv'

# Read load data from CSV file
times, loads = read_load_data_from_csv(csv_file_path)

# print(len(times),len(loads))
# print(times)
# print(loads)

times_2 = times[80:]
loads_2 = loads[80:]
print(len(times_2),len(loads_2))

# print("this is 2",times_2)
# print("this is 2",loads_2)
times_3 = []
time_sign = []
for i in range(len(times_2)):
    t_temp = times_2[i]- times_2[0]    
    times_3.append(t_temp)
print(times_3[2544:2547])
for i in range(1,len(times_3)):
    sign_temp = times_3[i]-times_3[i-1]
    if sign_temp <= 0:
        time_sign.append(i)
print(time_sign)
print(times_3[2546])
# for index in time_sign:
#     print(times_3[i])
#     del times_3[i]
#     del loads_2[i]
for i in range(len(time_sign)):
    del times_3[time_sign[i]]
    del loads_2[time_sign[i]]
print(len(times_3),len(loads_2))
# print(times_3)
print(time_sign)

print(times_3[2544:2547])

x = np.linspace(0,1,len(loads))
x2= np.linspace(0,1,len(loads_2))
# plt.plot(x,times)
# plt.plot(x2,times_2)
plt.plot(times,x)
# plt.plot(times_3,x2)
plt.show()

def write_to_csv(x, csv_file):
    with open(csv_file, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Column Header'])  # Write header row if needed
        for row in x:
            writer.writerow([row])

# Example usage:

csv_file_path = '/home/alex/VirtualLab/Materials/EXP_Raw/Old/output.csv'  # Path to the CSV file
write_to_csv(times_3, csv_file_path)












# LoadArea = 2
# Force_max = max(loads)
# CorrForce_max = Force_max/LoadArea
# Corrloads = []
# ratio = []
# for index,load in enumerate(loads):
#     Corrload = load/LoadArea
#     Corrloads.append(Corrload)
#     ratio_load = Corrload/CorrForce_max
#     ratio.append(ratio_load)


# times = [0] + times
# ratio = [0] + ratio
# zip = [val for pair in zip(times,ratio) for val in pair]

# %%

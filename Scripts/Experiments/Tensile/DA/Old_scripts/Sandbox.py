import csv 
import numpy as np
import matplotlib.pyplot as plt

# # Define a function to read load data from the CSV file
# def read_load_data_from_csv(csv_file):
#     times = []
#     positions = []
#     with open(csv_file, 'r') as file:
#         reader = csv.reader(file)
#         next(reader)  # Skip the header row
#         next(reader) #Skip 0 row.
#         for row in reader:
#             times.append(float(row[0]))
#             positions.append(float(row[6]))  # Assuming load is in the eighth column
#     return times, positions

# # Path to your CSV file containing load data
# csv_file_path = '/home/alex/VirtualLab/Materials/EXP_Raw/TiBA01_Ext.csv'

# # Read load data from CSV file
# times, positions = read_load_data_from_csv(csv_file_path)

# disp_pre = []
# for i in range(1,len(positions)):
#     disp_temp = (positions[i]-positions[0])/1000
#     disp_pre.append(disp_temp)
# disp = [0] + disp_pre

# times_2 = []

# for i in range(len(times)):
#     t_temp = times[i]- times[0]    
#     times_2.append(t_temp)

# time_sign = []
# for i in range(1,len(times_2)):
#     sign_temp = times_2[i]-times_2[i-1]
#     if sign_temp <= 0:
#         time_sign.append(i)


# for i in range(len(time_sign)):
#     del times_2[time_sign[i]]
#     del disp[time_sign[i]]


# t = times_2
# Displacement = max(disp)
# ratio = []
# for index,disp in enumerate(disp):
#     ratio_disp = disp/Displacement
#     ratio.append(ratio_disp)


# disp = str(disp)
# print(len(t),len(disp),len(ratio))
# data = zip(t,ratio)


# csv_file_path = '/home/alex/VirtualLab/Materials/EXP_Raw/Old/output_disp.csv'  # Path to the CSV file
# with open(csv_file_path, 'w', newline='') as file:
#     writer = csv.writer(file)
#     writer.writerow(['time', 'load read in', 'ratio', 'newload'])  # Writing header
#     writer.writerows(data)  # Writing data rows
# print(Displacement)
# Example usage:



# t = [0] + t
# ratio = [0] + ratio
# zip = [val for pair in zip(t,ratio) for val in pair]
# csv_file_path = '/home/alex/VirtualLab/Materials/EXP_Raw/Old/output.csv'  # Path to the CSV file
# write_to_csv(times_3, csv_file_path)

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
######################################################################################
# Define a function to read load data from the CSV file
def read_load_data_from_csv(csv_file):
    times = []
    strains = []
    with open(csv_file, 'r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip the header row
        next(reader) #Skip 0 row.
        for row in reader:
            times.append(float(row[0]))
            strains.append(float(row[8]))  # Assuming load is in the eighth column
    return times, positions

# Path to your CSV file containing load data
csv_file_path = '/home/alex/VirtualLab/Materials/EXP_Raw/TiBA01_Ext.csv'

# Read load data from CSV file
times, positions = read_load_data_from_csv(csv_file_path)

disp_pre = []
for i in range(1,len(positions)):
    disp_temp = (positions[i]-positions[0])/1000
    disp_pre.append(disp_temp)
disp = [0] + disp_pre

times_2 = []

for i in range(len(times)):
    t_temp = times[i]- times[0]    
    times_2.append(t_temp)

time_sign = []
for i in range(1,len(times_2)):
    sign_temp = times_2[i]-times_2[i-1]
    if sign_temp <= 0:
        time_sign.append(i)


for i in range(len(time_sign)):
    del times_2[time_sign[i]]
    del disp[time_sign[i]]


t = times_2
Displacement = max(disp)
ratio = []
for index,disp in enumerate(disp):
    ratio_disp = disp/Displacement
    ratio.append(ratio_disp)


disp = str(disp)
print(len(t),len(disp),len(ratio))
data = zip(t,ratio)


csv_file_path = '/home/alex/VirtualLab/Materials/EXP_Raw/Old/output_disp.csv'  # Path to the CSV file
with open(csv_file_path, 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['time', 'load read in', 'ratio', 'newload'])  # Writing header
    writer.writerows(data)  # Writing data rows
print(Displacement)
# %%

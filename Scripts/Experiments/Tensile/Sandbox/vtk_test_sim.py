import vtk
import csv

# Read the .vti file
reader = vtk.vtkXMLImageDataReader()
reader.SetFileName("/home/alex/VirtualLab/Scripts/Experiments/Tensile/Sandbox/TiBA01_Sim_0_131.vti")
reader.Update()

# Get the output
output = reader.GetOutput()

# Access the point data
point_data = output.GetPointData()

# Get the array for EPXX component
epxx_array = point_data.GetArray("Disp_Strain")

# Get extent, origin, and spacing
extent = output.GetExtent()
origin = output.GetOrigin()
spacing = output.GetSpacing()

# Calculate number of points in x and y directions
nx = extent[1] - extent[0] + 1
ny = extent[3] - extent[2] + 1

# Generate x, y coordinates
x_coords = [origin[0] + i * spacing[0] for i in range(nx)]
y_coords = [origin[1] + j * spacing[1] for j in range(ny)]

epxx_array_str = str(epxx_array)
print(len(epxx_array_str))
# epxx_list = []
# for i in range((epxx_array)):
#     epxx_temp = epxx_array.GetComponent(i,0)
#     epxx_list.append(epxx_temp)
# print(len(epxx_list))
# Extract EPXX values
data = []
epxx_val = []

for j in range(ny):
    for i in range(nx):
        index = j * nx + i
        epxx_value = epxx_array.GetComponent(index, 0)  # Index 0 corresponds to EPXX component
        data.append([x_coords[i], y_coords[j], epxx_value])
        epxx_val.append(epxx_value)
print(max(epxx_val))
print(epxx_val[400:450])
print(len(epxx_val))
# Save to CSV
with open("/home/alex/VirtualLab/Scripts/Experiments/Tensile/Sandbox/output_epxx.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["X", "Y", "EPXX"])
    writer.writerows(data)
# print(len(data[2:]))
# print(epxx_val)
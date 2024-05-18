import vtk
import csv
import numpy as np

# Read the .vti file
reader = vtk.vtkXMLImageDataReader()
reader.SetFileName("/home/alex/VirtualLab/Output/Tensile/WIP_TensileBenchmark/DA/TiBA02/IBSim/-25/Elastoplastic_SIMO_MIEHE/200_Adaptive_0.01/DIC_Prep/TiBA02_Sim/TiBA02_Sim_0_155.vti")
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
data = []
epxx_val = []

for j in range(ny):
    for i in range(nx):
        index = j * nx + i
        epxx_value = epxx_array.GetComponent(index, 0)  # Index 0 corresponds to EPXX component
        data.append([x_coords[i], y_coords[j], epxx_value])
        epxx_val.append(epxx_value)


reader = vtk.vtkXMLImageDataReader()
reader.SetFileName("/home/alex/VirtualLab/Materials/Tensile_DIC/TiBA02_Exp_pvd/TiBA02_Exp/TiBA02_Exp_0_214.vti")
reader.Update()

# Get the output
output = reader.GetOutput()

# Access the point data
point_data = output.GetPointData()

# Get the array for Eyy component
Eyy_array = point_data.GetArray("Eyy [S]")

# Save Eyy values to a list
Eyy_values = []
for i in range(Eyy_array.GetNumberOfTuples()):
    Eyy_values.append(Eyy_array.GetValue(i))


E_exp = Eyy_values
E_sim = epxx_val


filtered_pairs = [(exp, sim) for exp, sim in zip(E_exp, E_sim) if exp != 0 and sim != 0]

# Unzip the filtered pairs
filtered_E_exp, filtered_E_sim = zip(*filtered_pairs)

E_diff =[]
filt_exp = []
filt_sim = []
for i in range(len(filtered_E_sim)):
    temp = filtered_E_exp[i]-filtered_E_sim[i]
    E_diff.append(temp)
    exp_temp = filtered_E_exp[i]
    sim_temp = filtered_E_sim[i]
    filt_exp.append(exp_temp)
    filt_sim.append(sim_temp)


# Calculate the squared difference between corresponding elements
squared_diff = [(exp - sim) ** 2 for exp, sim in zip(filtered_E_exp, filtered_E_sim)]

# Calculate the mean of the squared differences
mean_squared_diff = np.mean(squared_diff)

# Calculate the square root of the mean squared difference to get the L2 error
L2_error = np.sqrt(mean_squared_diff)


print("Mean Directional Strain Exp: {:.2e}".format(np.mean(filt_exp)))
print("Max Directional Strain Exp: {:.2e}".format(max(filt_exp)))
print("Mean Directional Strain Sim: {:.2e}".format(np.mean(filt_sim)))
print("Max Directional Strain Sim: {:.2e}".format(max(filt_sim)))
print("L2 Error: {:.2e}".format(L2_error))
print("L2 Avg % Error: ",round(100*L2_error/(np.mean(filt_exp)),3),"%")
print("L2 Max % Error: ",round(100*L2_error/(max(filt_exp)),3),"%")
print(len(filt_exp))
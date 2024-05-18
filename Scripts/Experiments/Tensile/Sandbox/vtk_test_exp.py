import vtk

# Read the .vti file
reader = vtk.vtkXMLImageDataReader()
reader.SetFileName("/home/alex/VirtualLab/Scripts/Experiments/Tensile/Sandbox/TiBA01_Exp_0_10.vti")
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

# Print the first few values
print(Eyy_values[:10])  # Print the first 10 values
print(len(Eyy_values))

# You can now use Eyy_values list as you wish, e.g., saving it to a file

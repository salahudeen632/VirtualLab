import csv
import struct

def parse_vti_file(file_path):
    # Read the file in binary mode
    with open(file_path, 'rb') as f:
        # Find the start position of the AppendedData section
        for line in f:
            if line.strip().startswith(b'<AppendedData'):
                appended_data_start = line.find(b'>') + 1
                break
        else:
            raise ValueError("AppendedData section not found in the file.")

        # Seek to the start of AppendedData section
        f.seek(appended_data_start)

        # Read the binary data
        binary_data = f.read()

    # Print out more information about the binary data
    print("Length of binary data:", len(binary_data))
    num_samples = min(50, len(binary_data) // 8)  # Print at most 50 samples
    sample_values = struct.unpack('d' * num_samples, binary_data[:num_samples * 8])
    print("Sample values of binary data:", sample_values)

    # Continue with the rest of the parsing logic...



    # Extract Disp_Strain (EPYY) data
    disp_strain_data = []
    # The offset where Disp_Strain data starts (provided in the XML)
    offset = 207392
    num_bytes_per_double = 8  # Float64 has 8 bytes
    num_values = len(binary_data) // num_bytes_per_double
    for i in range(1, num_values, 6):  # Start from index 1 to extract EPYY component only
        disp_strain_data.append(struct.unpack('d', binary_data[i * num_bytes_per_double:
                                                            (i + 1) * num_bytes_per_double])[0])

    # Generate x, y coordinates
    origin = (-0.010999999940395355, -0.005843416787683964, 0)
    spacing = (0.0001848739485780732, 0.00016807419785731275, 0)
    extent = (0, 119, 0, 71, 0, 0)
    x_coords = []
    y_coords = []
    for i in range(extent[0], extent[1] + 1):
        for j in range(extent[2], extent[3] + 1):
            x_coords.append(origin[0] + i * spacing[0])
            y_coords.append(origin[1] + j * spacing[1])

    # Create dictionary with x, y coordinates as keys and Disp_Strain (EPYY) as values
    data_dict = {(x, y): disp_strain_data[i] for i, (x, y) in enumerate(zip(x_coords, y_coords))}
    print(len(x_coords))
    print(len(y_coords))
    print(len(disp_strain_data))
    return data_dict


def save_to_csv(data_dict, output_file):
    with open(output_file, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['X', 'Y', 'Disp_Strain_EPYY'])
        for (x, y), disp_strain in data_dict.items():
            writer.writerow([x, y, disp_strain])

if __name__ == "__main__":
    file_path = "/home/alex/VirtualLab/Scripts/Experiments/Tensile/Sandbox/TiBA01_Sim_0_131.vti"  # Specify the path to your VTK file
    output_file = "/home/alex/VirtualLab/Scripts/Experiments/Tensile/Sandbox/output.csv"  # Specify the output CSV file
    data_dict = parse_vti_file(file_path)
    save_to_csv(data_dict, output_file)
    print(f"Data saved to {output_file}")

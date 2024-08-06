import numpy as np
import csv
import sys
from pathlib import Path
from itertools import zip_longest
import matplotlib.pyplot as plt
from matplotlib import rcParams
from types import SimpleNamespace
home = str(Path.home())
project = 'WIP_TensileBenchmark'
parameter_path = f'{home}/VirtualLab/Input/Tensile/{project}'
sys.path.insert(0,parameter_path)

#### Pulls Vext X Co-ords from parameters.py to name output file. 
def main(DA2):
    DA = SimpleNamespace(**DA2)
    Vext1x= str(DA.Vext_1[0])
    Vext1y = str(DA.Vext_1[1])
    Vext2x= str(DA.Vext_2[0])
    Vext2y = str(DA.Vext_2[1])
    Vext_plane = DA.Vext_plane
    folder_name = DA.Name
    file_name = DA.Sample
    #### File inputs, calls Vext data from SIM, EXP data for associated sample, and input data taken from TiBA01_EXP to generate input SS curve.
    input_csv = f'{Vext_plane}_SS_{Vext1x},{Vext1y}_{Vext2x},{Vext2y}.csv'

    #### Load in the files.
    strain_sim,stress_sim = np.loadtxt(f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{input_csv}',delimiter=",",skiprows=1,usecols=(8,9),unpack=True)
    ### Using 0.2% strain offset to match exp and industrially accepted method for yield strength calc.
    ### Using values up to 0.3% strain to acquire gradient, matching exp methodology
    if DA.Materials == 'Ti6Al4V_Experiment':
        strain_upper_limit = 0.3
        strain_offset = 0.1
    if DA.Materials == 'Tungsten_400':
        strain_upper_limit = 0.1
        strain_offset = 0.1
    strain_lower_limit = 0.0
    
    max_line_strain = 2
    strain_to_lim = [x for x in strain_sim if x<strain_upper_limit]
    stress_to_lim = stress_sim[0:len(strain_to_lim)]
    strain_lim = [x for x in strain_to_lim if x>strain_lower_limit]
    stress_lim = stress_to_lim[(len(strain_to_lim)-len(strain_lim)):]

    elastic_gradient= []

    for i in range(len(strain_lim)):
        elastic_gradient.append(((stress_lim[i]-stress_lim[i-1])/(strain_lim[i]-strain_lim[i-1])))
    average_gradient = np.average(elastic_gradient)

    frequency = (1.5-strain_offset)/len(strain_sim)
    x = np.arange(strain_offset,max_line_strain,frequency)

    y = []
    y.append(0)

    for i in range(len(x)-1):
        y.append((y[i]+(average_gradient*frequency)))

    def intersection(X1, X2):
        x = np.union1d(X1[0], X2[0])
        y1 = np.interp(x, X1[0], X1[1])
        y2 = np.interp(x, X2[0], X2[1])
        dy = y1 - y2

        ind = (dy[:-1] * dy[1:] < 0).nonzero()[0]
        x1, x2 = x[ind], x[ind+1]
        dy1, dy2 = dy[ind], dy[ind+1]
        y11, y12 = y1[ind], y1[ind+1]
        y21, y22 = y2[ind], y2[ind+1]

        x_int = x1 - (x2 - x1) * dy1 / (dy2 - dy1)
        y_int = y11 + (y12 - y11) * (x_int - x1) / (x2 - x1)
        return x_int, y_int
    res = intersection([strain_sim, stress_sim], [x, y])
    plt.figure(figsize=(20,12))
    plt.plot(x,y,'k-',label= f'{strain_offset}% proof line, YM {round((average_gradient/10000000),3)} GPa')
    plt.plot(strain_sim,stress_sim,'b-',label=f'Sim Stress/Strain')
    plt.plot(res[0],res[1],'ro',label=f'Yield strength occurs at {round(float(res[0]),2)}% Strain & {round((float(res[1])/1000000),2)} MPa')
    plt.xlim(0,max(strain_sim))
    plt.ylim(0,1.1*max(stress_sim))
    plt.xlabel('Strain %')
    plt.ylabel('Stress (Pa)')
    plt.legend()
    plt.title(f'0.2 Proof Yield Stress {file_name} Simulation')
    plt.tight_layout()
    plt.savefig(f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/yield_strength_{strain_offset}.png')


    yield_stress = res[1]
    mesh_path = DA.Mesh_SubPath
    Vext_volume = np.loadtxt(f'{home}/VirtualLab/Output/Tensile/{project}/Meshes/{mesh_path}_CSA.csv',delimiter=',',skiprows=1,usecols=(2))
    csa = Vext_volume/0.025
    yield_force = round(float(yield_stress*csa*(-1)),2)

    output_file_name = f'YM_Yield_Stress_Step_{strain_offset}.csv'
    file_path = f'{home}/VirtualLab/Output/Tensile/{project}/{folder_name}/{output_file_name}'
    with open(file_path, 'w') as f:
        writer = csv.writer(f)
        writer.writerow(["Youngs Modulus","Yield Stress","Yield Strain pc","Yield Force"])
        writer.writerow([average_gradient,float(res[1]),float(res[0]),yield_force])
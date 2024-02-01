#
import h5py
import numpy as np
import os
import subprocess
import sys

from Scripts.Common.tools.MEDtools import MeshInfo
from Scripts.VLPackages.Salome.API import Run as SalomeRun
from types import SimpleNamespace as Namespace
from importlib import import_module
from pathlib import Path
home = str(Path.home())
project = 'WIP_TensileBenchmark'
parameter_path = f'{home}/VirtualLab/Input/Tensile/{project}'
sys.path.insert(0,parameter_path)
from Parameters import DA
Vext_plane = DA.Vext_plane
def Single(VL,DADict):

    #### From Images.py (Rhydians DA) At some point a refine of this will replace emrahs below for tidyness and completeness.
    ParametersDA = DADict['Parameters'].__dict__
    # ResultNames = getattr(Parameters,'ResultNames',[])
    # ResDir = "{}/{}".format(VL.PROJECT_DIR, DADict["Name"])

    #### From DIC_Tensile (Emrahs DA)
    ParametersMesh_Temp = VL._CreateParameters('Mesh')
    ParametersSim_Temp = VL._CreateParameters('Sim')
    ParametersDA_Temp = VL._CreateParameters('DA')

    DA_Key = list(ParametersDA_Temp.keys())[0]
    # ParametersDA = ParametersDA_Temp[DA_Key]

    Mesh_Key = list(ParametersMesh_Temp.keys())[0]
    ParametersMesh = ParametersMesh_Temp[Mesh_Key]

    Sim_Key = list(ParametersSim_Temp.keys())[0]
    ParametersSim = ParametersSim_Temp[Sim_Key]
    Parameters = DADict['Parameters']
    

    ResData = {} # empty dict for result data
    DADict['ParametersMesh'] = ParametersMesh
    DADict['ParametersDA'] = ParametersDA
    DADict['ParametersSim'] = ParametersSim 
    input_file= ParametersDA['Subject']
    file_name = input_file + '.rmed'
    file_path = os.path.join("{}/Aster/",file_name)
    print('This is file name:',file_name)


#============================================================================
    # results requested
    ResultScalar = ParametersDA['Scalar']

#============================================================================
    # result directory
    ResDir = "{}/{}".format(VL.PROJECT_DIR, ParametersSim['Name'])#, 'Aster') # where we keep result file .rmed
   # print("VL.PROJECT_DIR: ", VL.PROJECT_DIR)
    ResFile =  file_path.format(ResDir)                #os.listdir(ResDir): listing files in directory
    # image directory in results
    ImageDir = "{}/PostAster/ImageDir".format(ResDir)
    ResData = {'File':ResFile,
                'ImageDir':ImageDir}
              
    DADict['ResData'] = ResData
    if len(ResultScalar)!=0:    
        DAFile1 = "{}/ReactionForce_init.py"
        DAFile1_run = DAFile1.format(os.path.dirname(os.path.abspath(__file__)))
        DAFile2 = "{}/Vext_"+Vext_plane+".py"
        DAFile2_run = DAFile2.format(os.path.dirname(os.path.abspath(__file__)))
        DAFile3 = "{}/Stress_Strain.py"
        DAFile3_run = DAFile3.format(os.path.dirname(os.path.abspath(__file__)))
        DAFile4 = "{}/Default_Plots.py"
        DAFile4_run = DAFile4.format(os.path.dirname(os.path.abspath(__file__)))
        DAFile5 = "{}/Advanced_Plots.py"
        DAFile5_run = DAFile5.format(os.path.dirname(os.path.abspath(__file__)))
        DAFile6 = "{}/2D_Sim_Prep.py"
        DAFile6_run = DAFile6.format(os.path.dirname(os.path.abspath(__file__)))
        DAFile7 = "{}/DIC_Cut.py"
        DAFile7_run = DAFile7.format(os.path.dirname(os.path.abspath(__file__)))
        DAFile8 = "{}/02_yield.py"
        DAFile8_run = DAFile8.format(os.path.dirname(os.path.abspath(__file__)))
        DAFile9 = "{}/DIC_Cut.py"
        DAFile9_run = DAFile9.format(os.path.dirname(os.path.abspath(__file__)))
        

        GUI = getattr(Parameters, 'PVGUI', False)
        print('Running', DAFile1, "and",DAFile2,"and",DAFile3,"and",DAFile4,"and",DAFile5) 
        RC = SalomeRun(DAFile1_run, DataDict=DADict) #File does not require full salome launch, therefore does not require GUI even in VM
        print(DAFile1 , "Has been executed")
        print('################################')
        RC2 = SalomeRun(DAFile2_run, DataDict=DADict,GUI=GUI) #GUI must be called on VM for Vext.py
        print(DAFile2, "Has been executed")
        print('################################')
        # RC3 = subprocess.run(['python3',DAFile3_run])
        from Stress_Strain import main
        main(ParametersDA)
        print(DAFile3, "Has been executed")
        from Default_Plots import main
        main(ParametersDA)
        print(DAFile4, "Has been executed")
        # RC5 = subprocess.run(['python3',DAFile5_run])
        # print(DAFile5, "Has been executed")
        # print('################################')
        # RC6 = SalomeRun(DAFile6_run, DataDict=DADict,GUI=GUI) #GUI must be called on VM for DIC_Prep.py
        # print(DAFile6, "Has been executed")
        # print('################################')
        # RC7 = subprocess.run(['python3',DAFile7_run])
        # print(DAFile7, "Has been executed")
        # print('################################')
        from yield_point import main
        main(ParametersDA)
        print(DAFile8, "Has been executed")
        print('################################')
        # RC9 = subprocess.run(['python3',DAFile9_run])
        # print(DAFile9, "Has been executed")
        # print('################################')
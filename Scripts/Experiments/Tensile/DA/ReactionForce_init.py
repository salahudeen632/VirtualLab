import h5py
import sys
import os
sys.dont_write_bytecode=True
from Scripts.VLPackages.Salome.API import Run as SalomeRun
import salome
import numpy as np
from importlib import import_module
from Scripts.Common.tools.MEDtools import MeshInfo
import SalomeFunc

DADict = SalomeFunc.GetArgs()
ResData = DADict['ResData']
ParametersDA = DADict['ParametersDA']
ResFile = ResData['File']

g = h5py.File(ResFile, 'r')    

gRes_track = [] #  gRes_track =[[DX,DY,DZ],[EPXX,EPXY]] tuple list.
NCO = [] # number of components (attributes) in each field ,NCO = [2,3,5]              

if ParametersDA['Control'] == 'displacement_control':    
    gRes_track_force = g['/CHA/Disp_Reaction_Force']   
    NCO = int(gRes_track_force.attrs['NCO'])           
elif ParametersDA['Control'] == 'force_control':
    gRes_track_force = g['/CHA/Force_Reaction_Force']
    NCO = int(gRes_track_force.attrs['NCO'])  
else:
    print('***error in DA.Control keyword or output parameters Displacement/Stress/Strain/Force!***')
    print('***in ReactionForce_init.py***')

# As time independent and here we are looking only for data at each timestep, as it will be compared against other data identified by timestep not time.
steps = list(gRes_track_force.keys()) # temp values only in last step, steps = [000,001,002...,200]
time = [gRes_track_force[step].attrs['PDT'] for step in steps] #total_time

#time is not needed for super basic script as time independent.
cstep = []
ctime = []     

if ParametersDA['CaptureTime'] == 'all': # For acquiring reaction force, time increments are not important as it purely associates with each timestep for SS curves.
    iterator = len(steps)
    for time, step in zip(time, steps):
        ctime.append(time)
        cstep.append(step)
else: # finding a single step for a specific increment assigned in input file
    iterator = 1
    for time, step in zip(time, steps):
        if time == ParametersDA['CaptureTime'] :
            cstep.append(step)
            ctime.append(time)

meshdata = MeshInfo(ResFile)

# Selects group which must be setting in meshing stage before simulation. Looks for reac_noda there.
ObjectMesh = meshdata.GroupInfo('Constrain')
NodesID = ObjectMesh.Nodes
FileOut = open("{}/ReactionForce_init.txt".format(DADict['CALC_DIR']), 'w') # file for reaction force from one edge of specimen
print("->->->{}/ReactionForce_init.txt".format(DADict['CALC_DIR']))
TotalReactionForceDX = []
### Sums up reac_noda for all nodes on Constrain at each timestep and saves to file.
for g in range(iterator):
    data = gRes_track_force['{}/NOE/MED_NO_PROFILE_INTERNAL/CO'.format(cstep[g])][:]
    
    shape = (int(data.size/NCO))
    dataShaped = data.reshape((NCO, shape))
    TotalReactionForceDX = dataShaped[0, :]
    
    ReactionForceTempDX = 0

    for nodeID in NodesID:
        ReactionForceTempDX += TotalReactionForceDX[nodeID-1]*-1.0
    
    FileOut.write(str(ReactionForceTempDX))
    FileOut.write('\n')
FileOut.close()
print('#################')
print("Finished getting Reaction Force Data")
print("If running in GUI mode you may now close Salome_meca to continue DA")
import shutil
import os
import sys
sys.dont_write_bytecode=True
import numpy as np
import h5py
import matplotlib.pyplot as plt
import time
from bisect import bisect_left as bl
import shutil

from Scripts.Common.VLFunctions import MeshInfo,ASCIIname
from Scripts.Common.VLPackages import SalomeRun, ERMESRun


def HTC(VL, SimDict):
	'''
	This function calculates the Heat transfer coefficient between the fluid and pipe
	as a function of temperature. This data is used to apply a BC in the CodeAster simulation
	'''

	CreateHTC = getattr(SimDict['Parameters'], 'CreateHTC', True)

	# if None then no HTC will be generated
	if CreateHTC == None: return

	if CreateHTC:
		# Create a new set of HTC values based on pipe geometries and coolant properties
		from HTC.Coolant import Properties as ClProp
		from HTC.Pipe import PipeGeom
		from HTC.ITER import htc as htc_ITER
		from HTC.berglesrohsenow import get_T_onb

		Pipedict = SimDict['Parameters'].Pipe
		Pipe = PipeGeom(shape=Pipedict['Type'], pipediameter=Pipedict['Diameter'], length=Pipedict['Length'])

		Cooldict = SimDict['Parameters'].Coolant
		Coolant = ClProp(T=Cooldict['Temperature']+273, P=Cooldict['Pressure'], velocity=Cooldict['Velocity'])

		# Onset of Nucleat boiling
		T_onb = get_T_onb(Coolant,Pipe)

		# Starting WallTemp and increment between temperatures to check
		WallTemp, incr = 5, 5
		HTC = []
		while True:
			h = htc_ITER(Coolant, Pipe, WallTemp+273,T_onb=T_onb)
			# if h == 0: break
			if WallTemp > 200: break
			HTC.append([WallTemp, h])
			WallTemp += incr

		HTC = np.array(HTC)
		np.savetxt("{}/HTC.dat".format(SimDict['PREASTER']), HTC, fmt = '%.2f %.8f')
		np.savetxt("{}/HTC.dat".format(SimDict['TMP_CALC_DIR']), HTC, fmt = '%.2f %.8f')

	

	elif os.path.isfile("{}/HTC.dat".format(SimDict['PREASTER'])):
		### Use previous HTC values from PreAster directory
		shutil.copy("{}/HTC.dat".format(SimDict['PREASTER']), SimDict['TMP_CALC_DIR'])
	else:
		### Exit due to errors
		sys.exit("CreateHTC not 'True' and {} contains no HTC.dat file".format(SimDict['PREASTER']))
def Single(VL, SimDict):
        HTC(VL, SimDict)

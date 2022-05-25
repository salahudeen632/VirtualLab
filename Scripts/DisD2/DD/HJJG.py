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



def microstructure(VL,DDDict):
	'''
	Creates the .dat files which are needed to perform an ERMES simulation.
	For the current version of ERMES (12.5) a static analysis is performed first,
	which generates the currents, followed by a full wave simulation.

	Check flag will provide additional output to the terminal which is verified
	during ERMES_Conversion.
	'''

	# Electrostatic File
	# Define problem type
	Stat01 = "enforceMonotonicHelicity=0;\n" + \
	"targetStraightDislocationDensity=1e14;\n"+ \
	"fractionSessileStraightDislocationDensity=0.0;\n"+\
	"targetJoggedtDislocationDensity=1e13;\n"+\
	"jogFractionSessile=1;\n"+\
	"jogLength_M=-15.2196;\n"+\
	"jogLength_S=0.35353;\n"+\
	"jogHeight_M=-17.3789;\n"+\
	"jogHeight_S=0.3170;\n"+\
	"targetFrankReadDislocationDensity=0e14;\n"+\
	"FrankReadSizeMean=0.1e-6;\n"+\
	"FrankReadSizeStd=0.01e-6;\n"+\
	"FrankReadAspectRatioMean=2.0;\n"+\
	"FrankReadAspectRatioStd=1.0;\n"+\
	"targetSingleArmDislocationDensity=0e12;\n"+\
	"targetPrismaticLoopDensity=0e13;\n"+\
	"straightDislocationsSlipSystemIDs=-1 -1;\n"+\
	"straightDislocationsAngleFromScrewOrientation=90.0 90.0;\n"+\
	"pointsAlongStraightDislocations=0.0 0.0 0.0\n"+\
	"                                10.0 0.0 0.0;\n"+\
	"targetFrankLoopDensity=0e11;\n"+\
	"frankLoopRadiusMean=330e-10;\n"+\
	"frankLoopRadiusStd=0.0;\n"+\
	"frankLoopSides=8;\n"+\
	"fractionFrankVacancyLoops=0.5\n"+\
	"targetNonPlanarLoopDensity=0e12;\n"+\
	"nonPlanarLoopRadiusMean=1e-07;\n"+\
	"nonPlanarLoopSides=10;\n"+\
	"targetPeriodicLoopDensity=0e11;\n"+\
	"periodicLoopRadiusMean=1e-06;\n"+\
	"periodicLoopRadiusStd=0;\n"+\
	"periodicLoopSides=20;\n"+\
	"targetIrradiationLoopDensity=1e20;\n"+\
	"irradiationLoopsDiameterLognormalDistribution_M=3.37e-9;\n"+\
	"irradiationLoopsDiameterLognormalDistribution_S=0.47;\n"+\
	"irradiationLoopsDiameterLognormalDistribution_A=1.0e-9;\n"+\
	"fraction111Loops=0;\n"+\
	"mobile111Loops=0.5;\n"+\
	"irradiationLoopsNumberOfNodes=10; \n"+\
	"PrismaticLoopSizeMean=1183; \n"+\
	"PrismaticLoopSizeStd=1058; \n"+\
	"BasalLoopSizeMean=851; \n"+\
	"BasalLoopSizeStd=250; \n"+\
	"targetInclusionDensities=0e21 0e21; \n"+\
	"inclusionsDiameterLognormalDistribution_M=3.11e-8 3.11e-8; \n"+\
	"inclusionsDiameterLognormalDistribution_S=0.38    0.38; \n"+\
	"inclusionsDiameterLognormalDistribution_A=1.05e-8 1.05e-8; \n"+\
	"inclusionsTransformationStrains = 0.006 0.0 0.0 0.0 0.006 0.0 0.0 0.0 0.006\n"+\
	"                                  0.03 0.0 0.0 0.0 0.03 0.0 0.0 0.0 0.03; \n"+\
	"inclusionsPatterns = 0.1e-6 0.1e-6 0.1e-6\n"+\
	"                     0 0 0;\n"+\
	"inclusionsMobilityReduction=1.0 1.0;\n"+\
	"targetSFTdensity=0e24;\n"+\
	"sftSizeMean=2.5e-09;\n"+\
	"sftSizeStd=1e-9; \n"+\
	"sftPlaneIDs=-1 -1;\n"+\
	"sftIsInverted=0 0;\n"+\
	"sftSizes=2.5e-09 2.5e-09; \n"+\
	"sftBasePoints=0.0  10.0 47.0\n"+\
	"              0.0  10.0 53.0;\n"

	
	with open('{}/initialMicrostructure.txt'.format(DADict['PREdd1']),'w+') as f:
		f.write(Stat01)	
	Stat02 = "materialFile=../../MaterialsLibrary/W.txt;\n"+\
	"meshFile=../../MeshLibrary/small_block_structured1_fine_scaled_2order.msh;\n"+\
	"C2G1=1 0 0\n"+\
     	"     0 1 0\n"+\
     	"     0 0 1;\n"+\
	"A=2 0 0\n"+\
	"  0 2 0\n"+\
	"  0 0 2; \n"+\
	"x0=0 0 0;\n"
	with open('{}/polycrystal.txt'.format(DADict['PREdd1']),'w+') as f1:
		f1.write(Stat02)	

	

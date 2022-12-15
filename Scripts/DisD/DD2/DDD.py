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
from subprocess import Popen


def microstructure2(VL,DD2Dict):
	'''
	Creates the .dat files which are needed to perform an ERMES simulation.
	For the current version of ERMES (12.5) a static analysis is performed first,
	which generates the currents, followed by a full wave simulation.

	Check flag will provide additional output to the terminal which is verified
	during ERMES_Conversion.
	'''
	Parameters = DD2Dict["Parameters"]
	Stat01 = "#microstructureFile = ../MicrostructureLibrary/periodicDipole.txt;\n" + \
	"microstructureFile = ../MicrostructureLibrary/periodicDipoleDensity.txt;\n" + \
	"microstructureFile = ../MicrostructureLibrary/periodicLoopDensity.txt;\n" + \
	"#microstructureFile = ../MicrostructureLibrary/periodicLoops.txt;\n" + \
	"#microstructureFile = ../MicrostructureLibrary/inclusionsDensity.txt;\n" + \
	"#microstructureFile = ../MicrostructureLibrary/inclusionsIndividual.txt;\n"
	with open('{}/initialMicrostructure.txt'.format(DD2Dict['PREdd']),'w+') as f:
		f.write(Stat01)	
	Stat02 = "materialFile=/MaterialsLibrary/W.txt;\n"+\
	"enablePartials=0;\n"+\
	"absoluteTemperature = {};\n".format(getattr(Parameters,'temp',None))+ \
	"meshFile=/MeshLibrary/unitCube.msh; \n"+\
	"C2G1=0.577350269189626 0.577350269189626 -0.577350269189626 \n"+\
	"-0.408248290463863 0.816496580927726 0.408248290463863 \n"+\
	"0.707106781186548 0.000000000000000 0.707106781186548 ; \n"+\
	"A=1499.666666666667197 74.666666666666629 4.000000000000000 \n"+\
	"3.771236166328251 1500.009185157063257 74.953318805773961 \n"+\
	"75.117685445350801 0.000000000000000 1499.904219164232927 ;\n"+\
 	"x0=0.000000000000000 0.000000000000000 0.000000000000000 ;\n"+\
	"periodicFaceIDs=0 1 2 3 4 5 ;\n"
 
	with open('{}/polycrystal.txt'.format(DD2Dict['PREdd']),'w+') as f1:
		f1.write(Stat02)	

	Stat03 = "simulationType=2;\n"+\
	"useDislocations=1;\n"+\
	"useCracks=0;\n"+\
	"Nsteps=100000;\n"+\
	"startAtTimeStep = -1;\n"+\
	"useSubCycling=0;\n"+\
	"subcyclingBins=1 2 3 4 5 10; \n"+ \
	"externalLoadControllerName=UniformExternalLoadController;\n"+\
	"stepsBetweenBVPupdates = 1;\n"+\
	"virtualSegmentDistance=500;\n"+\
	"use_directSolver_FEM=1;\n"+\
	"solverTolerance=1e-7;\n"+\
	"surfaceDislocationNucleationModel=0; \n"+\
	"periodicImages_x=1;\n"+\
	"periodicImages_y=1;\n"+\
	"periodicImages_z=1;\n"+\
	"quadPerLength=0.1;\n"+\
	"timeIntegrationMethod=1;\n"+\
	"capMaxVelocity=0;\n"+\
	"timeStep=200;\n"+\
	"dxMax=10;\n"+\
	"use_velocityFilter=1;\n"+\
	"velocityReductionFactor=0.5;\n"+\
	"use_stochasticForce=0;\n"+\
	"stochasticForceSeed=-1;\n"+\
	"ddSolverType=0;\n"+\
	"outputFrequency=10;\n"+\
	"outputBinary=0;\n"+\
	"outputGlidePlanes=0;\n"+\
	"computeElasticEnergyPerLength=0;\n"+\
	"outputMeshDisplacement=0;\n"+\
	"outputFEMsolution=0;\n"+\
	"outputPlasticDistortionRate=1;\n"+\
	"outputDislocationLength=1;\n"+\
	"outputQuadraturePoints=1;\n"+\
	"outputLinkingNumbers=0;\n"+\
	"outputLoopLength=0;\n"+\
	"outputPeriodicConfiguration=0;\n"+\
	"coreSize=5.0;\n"+\
	"remeshFrequency=1;\n"+\
	"Lmin=0.025;\n"+\
	"Lmax=0.080;\n"+\
	"nodeRemoveAngleDeg=60;\n"+\
	"relativeAreaThreshold=0.001;\n"+\
	"maxJunctionIterations=1;\n"+\
	"collisionTol=5;\n"+\
	"mergeGlissileJunctions=0;\n"+\
	"surfaceAttractionDistance=20;\n"+\
	"crossSlipModel=0;\n"+\
	"crossSlipDeg=2.0;\n"+\
	"grainBoundaryTransmissionModel=0;\n"+\
	"parametrizationExponent=0.5;\n"+\
	"useLineTension=0;\n"+\
	"alphaLineTension=1.0;\n"+\
	"computeDDinteractions=1;\n"+\
	"verboseLoopNetwork=0;\n"+\
	"verboseDislocationNetwork=0;\n"+\
	"verboseDislocationLoop=0;\n"+\
	"verboseDislocationLoopNode=0;\n"+\
	"verboseDislocationLoopLink=0;\n"+\
	"verboseDislocationNode=0;\n"+\
	"verboseDislocationSegment=0;\n"+\
	"verboseJunctions=0;\n"+\
	"verboseRemesh=0;\n"+\
	"verboseNodeContraction=0;\n"+\
	"verboseCrossSlip=0;\n"+\
	"outputSegmentPairDistances=0;\n"+\
	"outputDislocationStiffnessAndForce=0;\n"


	with open('{}/DD.txt'.format(DD2Dict['PREdd']),'w+') as f1:
		f1.write(Stat03)

	Stat04 = "enable=1;\n"+\
	"relaxSteps=0;\n"+\
	"ExternalStress0 =0.0 0.0 0.0\n"+\
	"		 0.0 0.0 0.0\n"+\
	"		 0.0 0.0 0.0;\n"+\
	"ExternalStressRate =0.0 0.0 0.0\n"+\
	"		 0.0 0.0 0.0\n"+\
	"		 0.0 0.0 0.0;\n"+\
	"ExternalStrain0 =0.0 0.0 0.0\n"+\
	"		 0.0 0.0 0.0\n"+\
	"		 0.0 0.0 0.0;\n"+\
	"ExternalStrainRate =0.0 0.0 0.0\n"+\
	"		 0.0 0.0 0.0\n"+\
	"		 0.0 0.0 {};	\n".format(getattr(Parameters,'strainrate',None))+ \
	"MachineStiffnessRatio =0.0 0.0 1e20  0.0 0.0 0.0; \n"
	with open('{}/uniformExternalLoadController.txt'.format(DD2Dict['PREdd']),'w+') as f1:
		f1.write(Stat04)


	Stat04 = "# This files generates a density of inclusions with random position and diameter.\n"+\
	"# The random diameter d is generated from a 3-parameters log-normal distribution with probability\n"+\
	"# p(d)=A/(S*d*sqrt(2*pi))*exp(-(ln(d/M))^2/(2*S^2))\n"+\
	"type=Inclusions;\n"+\
	"style=density; \n"+\
	"tag=incd0;\n"+\
	"allowOverlap=0;\n"+\
	"targetDensity={};\n".format(getattr(Parameters,'inclusions',None))+ \
	"diameterLognormalDistribution_M=3.11e-8; #[m] of log-normal diameter M\n"+\
	"diameterLognormalDistribution_S=0.38; #[-] of log-normal distribution parameter S\n"+\
	"diameterLognormalDistribution_A=1.05e-8; #[m] log-normal distribution parameter A\n"+\
	"transformationEigenDistortion = 0.003 0.0 0.0 0.0 0.003 0.0 0.0 0.0 0.003; # [-] inclusion eigendistortion components 11,12,13,21,22,23,31,32,33\n"+\
	"patternVector=0.0 0.0 0.0e-7;\n"+\
	"velocityReductionFactor=1; [-] multiplicative factor applied to dislocation velocity if inside inclusion\n"
	with open('{}/inclusionsDensity.txt'.format(DD2Dict['PREdd4']),'w+') as f1:
		f1.write(Stat04)
        
	Stat04 = "type=PeriodicDipole;\n"+\
	"style=density;\n"+\
	"tag=pdd0;\n"+\
	"targetPeriodicDipoleDensity=0e13; # [m^-2] dislocation density \n"
	with open('{}/periodicDipoleDensity.txt'.format(DD2Dict['PREdd4']),'w+') as f1:
		f1.write(Stat04)


	Stat04 = "type=PeriodicLoop;\n"+\
	"style=density;\n"+\
	"tag=plpd0;\n"+\
	"targetDensity={};\n".format(getattr(Parameters,'periodicloops',None))+ \
	"radiusDistributionMean=1e-06; [m] mean of loop radii\n"+\
	"radiusDistributionStd=0; [m] std of loop radii\n"+\
	"numberOfSides=20; [-] number of sides in each loop polygon\n"
	with open('{}/periodicLoopDensity.txt'.format(DD2Dict['PREdd4']),'w+') as f1:
		f1.write(Stat04)

	source_dir = '/home/s.s.mohamedkunju/MoDELib/tutorials/DislocationDynamics/MeshLibrary'
	destination_dir = '{}/MeshLibrary'.format(DD2Dict['PREdd'])

	if os.path.isdir(destination_dir):
	  
	   shutil.rmtree(destination_dir)
     

	shutil.copytree(source_dir, destination_dir)
	source_dir1 = '/home/s.s.mohamedkunju/MoDELib/tutorials/DislocationDynamics/MaterialsLibrary'
	destination_dir1 = '{}/MaterialsLibrary'.format(DD2Dict['PREdd'])
	if os.path.isdir(destination_dir1):
	  
	   shutil.rmtree(destination_dir1)
	shutil.copytree(source_dir1, destination_dir1)


	original = '/home/s.s.mohamedkunju/MoDELib/Makefile'
	target = '{}/Makefile'.format(DD2Dict['PREdd1'])

	shutil.copyfile(original, target)
	cmd = "make -f {}/Makefile".format(DD2Dict['PREdd1'])
	process = Popen([cmd],stdout=sys.stdout, stderr=sys.stderr,shell='TRUE',cwd=DD2Dict['PREdd1'])
	process.wait()
	original = '/home/s.s.mohamedkunju/MoDELib/tools/MicrostructureGenerator/microstructureGenerator'
	target = '{}/microstructureGenerator'.format(DD2Dict['PREdd1'])

	shutil.copyfile(original, target)
	cmd = "chmod +x {}/microstructureGenerator".format(DD2Dict['PREdd1'])
	process = Popen([cmd],stdout=sys.stdout, stderr=sys.stderr,shell='TRUE',cwd=DD2Dict['PREdd1'])
	process.wait()
	cmd = "{}/./microstructureGenerator".format(DD2Dict['PREdd1'])
	process1 = Popen([cmd],stdout=sys.stdout, stderr=sys.stderr,shell='TRUE',cwd=DD2Dict['PREdd1'])
	process1.wait()

	original = '/home/s.s.mohamedkunju/MoDELib/tools/DDomp/DDomp'
	target = '{}/DDomp'.format(DD2Dict['PREdd1'])

	shutil.copyfile(original, target)
	cmd = "chmod +x {}/DDomp".format(DD2Dict['PREdd1'])
	process = Popen([cmd],stdout=sys.stdout, stderr=sys.stderr,shell='TRUE',cwd=DD2Dict['PREdd1'])
	process.wait()
	cmd = "{}/./DDomp".format(DD2Dict['PREdd1'])
	process1 = Popen([cmd],stdout=sys.stdout, stderr=sys.stderr,shell='TRUE',cwd=DD2Dict['PREdd1'])
	process1.wait()




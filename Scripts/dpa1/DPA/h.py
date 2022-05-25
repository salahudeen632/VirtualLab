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
 
def microstructure(VL,DPADict):
	Parameters = DPADict["Parameters"]

	myPath='/home/salahudeen/VirtualLab/dpa'
	myFileName ='heatingneucu'+ str(0)+'.dat'



	f = open(myPath+'/'+myFileName,'r')

	lines=f.readlines()
	noden = [(line.strip().split())for line in lines]
	e=len(noden)




	TT=[]
	TT2=[]
	TT1=[]
	TT3=[]
	for j in range(0,e):
            TT.append(str(int(noden[j][0])+int(1))) 
   
            TT1.append((float(noden[j][1]))) 
            TT3.append((float(noden[j][2]))) 
            
            max1=max(TT3)
      
	NbClusters=10

	JH_Vol1 = np.array(TT1)*max1
	sum1=np.sum(JH_Vol1)
	print(sum1)
	JH_Vol=JH_Vol1.astype(np.float64)
	from sklearn.cluster import KMeans
	elements1 = np.array(TT)
        
	Elements=elements1.astype(np.int64)		
	X = JH_Vol.reshape(-1,1)

	X_sc = (X - X.min())/(X.max()-X.min())
	kmeans = KMeans(n_clusters=NbClusters).fit(X_sc)

		# Goodness of Fit Value is a metric of how good the clustering is
	SDAM = ((X_sc - X_sc.mean())**2).sum() # Squared deviation for mean array
	SDCM = kmeans.inertia_ # Squared deviation class mean
	GFV = (SDAM-SDCM)/SDAM # Goodness of fit value

	EM_Groups = [Elements[kmeans.labels_==i] for i in range(NbClusters)]
	EM_Loads = kmeans.cluster_centers_*(X.max()-X.min()) + X.min()


	sorted_y, sorted_x = zip(*sorted(zip(EM_Loads, EM_Groups)))
	myFileNamecu ='heatingneucu'+ str(int(getattr(Parameters,'dpa',None)))+'_dpa'
	myFileNamecu1 ='heatingneucu'+ str(int(getattr(Parameters,'dpa',None)))+'_dpa_groups'
	
	np.savetxt(myPath+'/'+myFileNamecu, sorted_y, delimiter = '\t') 
	path6 = os.path.join(myPath,'dpacu'+ str(int(getattr(Parameters,'dpa',None))))
	f6=open(path6,"w")
	for i in range(len(sorted_x)):
	    path1 = os.path.join(myPath,'heatingneucu'+ str(int(getattr(Parameters,'dpa',None)))+'_dpa'+str(i))
	    f=open(path1,"w")
            
	    ff=sorted_y[i][0]*len(sorted_x[i])
    
	    vol=.3*len(sorted_x[i])
  	    
	    displacements_per_source_neutron = ff/ (2*40)

	    displacements_per_source_neutron_with_recombination = displacements_per_source_neutron*0.8
   
	    fusion_power = 2e6  # units Watts
	    energy_per_fusion_reaction = 14e6  # units eV
	    eV_to_Joules = 1.60218e-19  # multiplication factor to convert eV to Joules
	    number_of_neutrons_per_second = fusion_power / (energy_per_fusion_reaction * eV_to_Joules)

	    number_of_neutrons_per_year = number_of_neutrons_per_second * 60 * 60 *24*(int(getattr(Parameters,'days',None)))
   
	    displacements_for_all_atoms = number_of_neutrons_per_year * displacements_per_source_neutron_with_recombination
	    iron_atomic_mass_in_g = 64*1.66054E-24  # molar mass multiplier by the atomic mass unit (u)
	    number_of_iron_atoms =  vol* 8.9 / (iron_atomic_mass_in_g)
	    DPA = displacements_for_all_atoms / number_of_iron_atoms
	    f6=open(path6,"a")
	    f6.write(str(float(DPA))+"\n") 
   
    
	    for j in range(len(sorted_x[i])):
	        f.write(str(float(ff))+' '+str(float(DPA))+' '+str(int(sorted_x[i][j]))+' '+str(i)+"\n") 


	

	myPath='/home/salahudeen/VirtualLab/dpa'
	myFileName ='heatingneutu'+ str(0)+'.dat'



	f = open(myPath+'/'+myFileName,'r')

	lines=f.readlines()
	noden = [(line.strip().split())for line in lines]
	e=len(noden)




	TT=[]
	TT2=[]
	TT1=[]
	TT3=[]
	for j in range(0,e):
            TT.append(str(int(noden[j][0])+int(1))) 
   
            TT1.append((float(noden[j][1]))) 
            TT3.append((float(noden[j][2]))) 
            
            max1=max(TT3)
          
   
	NbClusters=15

	JH_Vol1 = np.array(TT1)*max1
	sum2=np.sum(JH_Vol1)
	print(sum2)
	JH_Vol=JH_Vol1.astype(np.float64)
	from sklearn.cluster import KMeans
	elements1 = np.array(TT)

	Elements=elements1.astype(np.int64)		
	X = JH_Vol.reshape(-1,1)

	X_sc = (X - X.min())/(X.max()-X.min())
	kmeans = KMeans(n_clusters=NbClusters).fit(X_sc)

		# Goodness of Fit Value is a metric of how good the clustering is
	SDAM = ((X_sc - X_sc.mean())**2).sum() # Squared deviation for mean array
	SDCM = kmeans.inertia_ # Squared deviation class mean
	GFV = (SDAM-SDCM)/SDAM # Goodness of fit value

	EM_Groups = [Elements[kmeans.labels_==i] for i in range(NbClusters)]
	EM_Loads = kmeans.cluster_centers_*(X.max()-X.min()) + X.min()


	sorted_y, sorted_x = zip(*sorted(zip(EM_Loads, EM_Groups)))
	myFileNamecu ='heatingneutu'+ str(int(getattr(Parameters,'dpa',None)))+'_dpa'
	myFileNamecu1 ='heatingneutu'+ str(int(getattr(Parameters,'dpa',None)))+'_dpa_groups'
	
	np.savetxt(myPath+'/'+myFileNamecu, sorted_y, delimiter = '\t')
	s=0
	path5 = os.path.join(myPath,'dpatu'+ str(int(getattr(Parameters,'dpa',None))))
	f5=open(path5,"w") 
	for i in range(len(sorted_x)):
	    path1 = os.path.join(myPath,'heatingneutu'+ str(int(getattr(Parameters,'dpa',None)))+'_dpa'+str(i))
	    f=open(path1,"w")
	    ff=sorted_y[i][0]*len(sorted_x[i])
	    s=s+len(sorted_x[i])
	    vol=.3*len(sorted_x[i])
  
	    displacements_per_source_neutron = ff/ (2*90)

	    displacements_per_source_neutron_with_recombination = displacements_per_source_neutron*0.8
   
	    fusion_power = 2e6  # units Watts
	    energy_per_fusion_reaction = 14e6  # units eV
	    eV_to_Joules = 1.60218e-19  # multiplication factor to convert eV to Joules
	    number_of_neutrons_per_second = fusion_power / (energy_per_fusion_reaction * eV_to_Joules)

	    number_of_neutrons_per_year = number_of_neutrons_per_second * 60 * 60 *24*(int(getattr(Parameters,'days',None)))
   
	    displacements_for_all_atoms = number_of_neutrons_per_year * displacements_per_source_neutron_with_recombination
	    iron_atomic_mass_in_g = 183*1.66054E-24  # molar mass multiplier by the atomic mass unit (u)
	    number_of_iron_atoms =  vol* 19.6 / (iron_atomic_mass_in_g)
	    DPA = displacements_for_all_atoms / number_of_iron_atoms
	    f5=open(path5,"a")
	    f5.write(str(float(DPA))+"\n") 
   
    
	    for j in range(len(sorted_x[i])):
	        f.write(str(float(ff))+' '+str(float(DPA))+' '+str(int(sorted_x[i][j]))+' '+str(i)+"\n") 

    
	
	print(s)
	myPath='/home/salahudeen/VirtualLab/dpa'
	myFileName ='heatingneucucr'+ str(0)+'.dat'



	f = open(myPath+'/'+myFileName,'r')

	lines=f.readlines()
	noden = [(line.strip().split())for line in lines]
	e=len(noden)




	TT=[]
	TT2=[]
	TT1=[]
	TT3=[]
	for j in range(0,e):
            TT.append(str(int(noden[j][0])+int(1))) 
   
            TT1.append((float(noden[j][1]))) 
            TT3.append((float(noden[j][2]))) 
            
            max1=max(TT3)
          
	NbClusters=10

	JH_Vol1 = np.array(TT1)*max1
	
	sum3=np.sum(JH_Vol1)
	print(sum3)
	JH_Vol=JH_Vol1.astype(np.float64)
	from sklearn.cluster import KMeans
	elements1 = np.array(TT)

	Elements=elements1.astype(np.int64)		
	X = JH_Vol.reshape(-1,1)

	X_sc = (X - X.min())/(X.max()-X.min())
	kmeans = KMeans(n_clusters=NbClusters).fit(X_sc)

		# Goodness of Fit Value is a metric of how good the clustering is
	SDAM = ((X_sc - X_sc.mean())**2).sum() # Squared deviation for mean array
	SDCM = kmeans.inertia_ # Squared deviation class mean
	GFV = (SDAM-SDCM)/SDAM # Goodness of fit value

	EM_Groups = [Elements[kmeans.labels_==i] for i in range(NbClusters)]
	EM_Loads = kmeans.cluster_centers_*(X.max()-X.min()) + X.min()


	sorted_y, sorted_x = zip(*sorted(zip(EM_Loads, EM_Groups)))
	myFileNamecu ='heatingneucucr'+ str(int(getattr(Parameters,'dpa',None)))+'_dpa'
	myFileNamecu1 ='heatingneucucr'+ str(int(getattr(Parameters,'dpa',None)))+'_dpa_groups'
	np.savetxt(myPath+'/'+myFileNamecu, sorted_y, delimiter = '\t') 
	
	for i in range(len(sorted_x)):
	    path1 = os.path.join(myPath,'heatingneucucr'+ str(int(getattr(Parameters,'dpa',None)))+'_dpa'+str(i))
	    f=open(path1,"w")
	    ff=sorted_y[i][0]*len(sorted_x[i])
    
	    vol=.3*len(sorted_x[i])
  
	    displacements_per_source_neutron = ff/ (2*20)

	    displacements_per_source_neutron_with_recombination = displacements_per_source_neutron*0.8
   
	    fusion_power = 2e6  # units Watts
	    energy_per_fusion_reaction = 14e6  # units eV
	    eV_to_Joules = 1.60218e-19  # multiplication factor to convert eV to Joules
	    number_of_neutrons_per_second = fusion_power / (energy_per_fusion_reaction * eV_to_Joules)

	    number_of_neutrons_per_year = number_of_neutrons_per_second * 60 * 60 *24*(int(getattr(Parameters,'days',None)))
   
	    displacements_for_all_atoms = number_of_neutrons_per_year * displacements_per_source_neutron_with_recombination
	    iron_atomic_mass_in_g = 64*1.66054E-24  # molar mass multiplier by the atomic mass unit (u)
	    number_of_iron_atoms =  vol* 8.9 / (iron_atomic_mass_in_g)
	    DPA = displacements_for_all_atoms / number_of_iron_atoms
    
   
    
	    for j in range(len(sorted_x[i])):
	        f.write(str(float(ff))+' '+str(float(DPA))+' '+str(int(sorted_x[i][j]))+' '+str(i)+"\n") 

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
	myFileName ='heatingneucu'+ str(int(getattr(Parameters,'dpa',None)))+'.dat'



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
   
	NbClusters=10

	JH_Vol1 = np.array(TT1)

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
	for i in range(len(sorted_x)):
	    path1 = os.path.join(myPath,'heatingneucu'+ str(int(getattr(Parameters,'dpa',None)))+'_dpa'+str(i))
	    f=open(path1,"w")
    
    
	    for j in range(len(sorted_x[i])):
	        f.write(str(float(sorted_y[i]))+' '+str(int(sorted_x[i][j]))+' '+str(i)+"\n") 

	

	myPath='/home/salahudeen/VirtualLab/dpa'
	myFileName ='heatingneutu'+ str(int(getattr(Parameters,'dpa',None)))+'.dat'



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
   
	NbClusters=10

	JH_Vol1 = np.array(TT1)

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
	for i in range(len(sorted_x)):
	    path1 = os.path.join(myPath,'heatingneutu'+ str(int(getattr(Parameters,'dpa',None)))+'_dpa'+str(i))
	    f=open(path1,"w")
    
    
	    for j in range(len(sorted_x[i])):
	        f.write(str(float(sorted_y[i]))+' '+str(int(sorted_x[i][j]))+' '+str(i)+"\n") 

	

	myPath='/home/salahudeen/VirtualLab/dpa'
	myFileName ='heatingneucucr'+ str(int(getattr(Parameters,'dpa',None)))+'.dat'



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
   
	NbClusters=10

	JH_Vol1 = np.array(TT1)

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
    
    
	    for j in range(len(sorted_x[i])):
	        f.write(str(float(sorted_y[i]))+' '+str(int(sorted_x[i][j]))+' '+str(i)+"\n") 



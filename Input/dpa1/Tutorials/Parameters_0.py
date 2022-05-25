from types import SimpleNamespace as Namespace
import numpy as N
##########################
######## Meshing #########
##########################

##########################
####### Simulation #######
##########################
#
#Sim = Namespace()
DPA= Namespace()



dpa=[0,1]
#Sim.Name = ['d1'+ str(x) for x in range(2)]
#SZZ3=[]
#for x in range(2):
#    SZZ3.append('py2')



#Sim.AsterFile = SZZ3
#Sim.dpa=dpa
DPA.Name=['DPA'+ str(x) for x in range(2)]
DPA.dpa=[0,1]
DPA.days=[100,1000]
DPA.File=['h','h']
Mesh = Namespace()
Mesh.Name = ['Notch2','Notch3']

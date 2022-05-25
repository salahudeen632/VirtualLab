from types import SimpleNamespace as Namespace
import numpy as N
import os
##########################
######## Meshing #########
##########################

##########################
####### Simulation #######
##########################
Sim = Namespace()

#DPA = Namespace()


dpa1=[0,1]
dpa=[0,1]
dpalen=len(dpa1)
Sim.Name = ['ParametricSim'+ str(x) for x in range(2)]
#DPA.Name = ['DPA'+ str(x) for x in range(3)]
SZZ3=[]

for x in range(2):
    SZZ3.append('py3')



Sim.AsterFile = SZZ3
Sim.dpa=dpa

#DPA.dpa=dpa
myPath='/home/salahudeen/VirtualLab/dpa'
path2 = os.path.join(myPath,'dpatot')
f2=open(path2,"w")
f2.close()
for i in range(0,dpalen):
    path1 = os.path.join(myPath,'dpatu'+ str(int(dpa1[i])))
    f=open(path1,"r")
    lines=f.readlines()
    for line in lines:
        f3=open(path2,"a")
    
        f3.write(str(float(line))+"\n")
f3.close() 
f.close()       
myPath='/home/salahudeen/VirtualLab/dpa'
path2 = os.path.join(myPath,'dpatotcu')
f2=open(path2,"w")
f2.close()
for i in range(0,dpalen):
    path1 = os.path.join(myPath,'dpacu'+ str(int(dpa1[i])))
    f=open(path1,"r")
    lines=f.readlines()
    for line in lines:
        f3=open(path2,"a")
    
        f3.write(str(float(line))+"\n")
        f3.close()


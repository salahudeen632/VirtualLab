from types import SimpleNamespace as Namespace
import numpy as N
##########################
######## Meshing #########
##########################

##########################
####### Simulation #######
##########################
Sim = Namespace()

flz=[]
f=open('/home/salahudeen/VirtualLab/neutron/flzz.txt',"r")
for line in f:
    flz.append(float(line))

flzz=N.array(flz)

npt2=len(flzz)
     
npt1=int(npt2) 
f=open('/home/salahudeen/VirtualLab/neutron/npt1tu2.txt',"w")
f.write(str(npt1))  
SZZ2=[]
f=open('/home/salahudeen/VirtualLab/neutron/npt1tu2.txt',"r")
for line in f:
    SZZ2.append(int(line))

v1=N.array(SZZ2) 




flx=[]
f=open('/home/salahudeen/VirtualLab/neutron/flxx.txt',"r")
for line in f:
    flx.append(float(line))

flxx=N.array(flx)

flx1=[]
for i in range(v1[0]):
    flx1.append(flxx[i])

fly=[]
f=open('/home/salahudeen/VirtualLab/neutron/flyy.txt',"r")
for line in f:
    fly.append(float(line))

flyy=N.array(fly)

fly1=[]
for i in range(v1[0]):
    fly1.append(flyy[i])



flz1=[]
for i in range(v1[0]):
    flz1.append(flzz[i])





te=[]
f=open('/home/salahudeen/VirtualLab/neutron/tem1.txt',"r")
for line in f:
    te.append(float(line))

te1=N.array(te)

te2=[]
for i in range(v1[0]):
    te2.append(te1[i])


epma=[]
f=open('/home/salahudeen/VirtualLab/neutron/epmatu2.txt',"r")
for line in f:
    epma.append(float(line))




Sim.epma=epma



Sim.Name = ['ParametricSim'+ str(x) for x in range(v1[0])]

SZZ3=[]

for x in range(v1[0]):
    SZZ3.append('py4')




Sim.te=te2


Sim.bc1=flx1

Sim.bc2=fly1
Sim.bc3=flz1




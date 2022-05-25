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
f=open('/home/salahudeen/VirtualLab/homogenization/flzz.txt',"r")
for line in f:
    flz.append(float(line))

flzz=N.array(flz)

npt2=len(flzz)
     
npt1=int(npt2) 
f=open('/home/salahudeen/VirtualLab/homogenization/npt1tu2.txt',"w")
f.write(str(npt1))  
SZZ2=[]
f=open('/home/salahudeen/VirtualLab/homogenization/npt1tu2.txt',"r")
for line in f:
    SZZ2.append(int(line))

v1=N.array(SZZ2) 




flx=[]
f=open('/home/salahudeen/VirtualLab/homogenization/flxx.txt',"r")
for line in f:
    flx.append(float(line))

flxx=N.array(flx)

flx1=[]
for i in range(v1[0]):
    flx1.append(flxx[i])

fly=[]
f=open('/home/salahudeen/VirtualLab/homogenization/flyy.txt',"r")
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
f=open('/home/salahudeen/VirtualLab/homogenization/tem1.txt',"r")
for line in f:
    te.append(float(line))

te1=N.array(te)

te2=[]
for i in range(v1[0]):
    te2.append(te1[i])




Sim.Name = ['ParametricSim'+ str(x) for x in range(v1[0])]

SZZ3=[]

for x in range(v1[0]):
    SZZ3.append('py4')




Sim.te=te2


Sim.bc1=flx1

Sim.bc2=fly1
Sim.bc3=flz1














SXX=[]
f=open('/home/salahudeen/VirtualLab/homogenization/epxx1tu2.txt',"r")
for line in f:
    SXX.append(float(line.strip('\n')))

gaussxx=N.array(SXX)



SYY=[]
f=open('/home/salahudeen/VirtualLab/homogenization/epyy1tu2.txt',"r")
for line in f:
    SYY.append(float(line.strip('\n')))

gaussyy=N.array(SYY)


SZZ=[]
f=open('/home/salahudeen/VirtualLab/homogenization/epzz1tu2.txt',"r")
for line in f:
    SZZ.append(float(line.strip('\n')))

gausszz=N.array(SZZ)




SXY=[]
f=open('/home/salahudeen/VirtualLab/homogenization/dudy1tu2.txt',"r")
for line in f:
    SXY.append(float(line.strip('\n')))

gaussdudy=N.array(SXY)


SXY1=[]
f=open('/home/salahudeen/VirtualLab/homogenization/dudz1tu2.txt',"r")
for line in f:
    SXY1.append(float(line.strip('\n')))

gaussdudz=N.array(SXY1)





SXZ1=[]
f=open('/home/salahudeen/VirtualLab/homogenization/dvdz1tu2.txt',"r")
for line in f:
    SXZ1.append(float(line.strip('\n')))

gaussdvdz=N.array(SXZ1)



npt2=len(gaussdvdz)
npt1=int(npt2)

f=open('/home/salahudeen/VirtualLab/homogenization/npt1.txt',"w")
f.write(str(npt1))  
SZZ2=[]
f=open('/home/salahudeen/VirtualLab/homogenization/npt1.txt',"r")
for line in f:
    SZZ2.append(int(line))

v1=N.array(SZZ2) 





epgpoint=[]
f=open('/home/salahudeen/VirtualLab/homogenization/epgpointtu2.txt',"r")
for line in f:
    epgpoint.append(float(line))
epgpoint1=[]
for i in range(v1[0]):
    epgpoint1.append(epgpoint[i])




eppoint=[]
f=open('/home/salahudeen/VirtualLab/homogenization/eppointtu2.txt',"r")
for line in f:
    eppoint.append(float(line))

eppoint1=[]
for i in range(v1[0]):
    eppoint1.append(eppoint[i])

epma=[]
f=open('/home/salahudeen/VirtualLab/homogenization/epmatu2.txt',"r")
for line in f:
    epma.append(float(line))


epma1=[]
for i in range(v1[0]):
    epma1.append(epma[i])

gaussxx1=[]
for i in range(v1[0]):
    gaussxx1.append(gaussxx[i])


gaussyy1=[]
for i in range(v1[0]):
    gaussyy1.append(gaussyy[i])


gausszz1=[]
for i in range(v1[0]):
    gausszz1.append(gausszz[i])

gaussdudy1=[]
for i in range(v1[0]):
    gaussdudy1.append(gaussdudy[i])

gaussdudz1=[]
for i in range(v1[0]):
    gaussdudz1.append(gaussdudz[i])


gaussdvdz1=[]
for i in range(v1[0]):
    gaussdvdz1.append(gaussdvdz[i])

Sim.Name = ['ParametricSim'+ str(x) for x in range(v1[0])]

SZZ3=[]

for x in range(v1[0]):
    SZZ3.append('py4')



Sim.AsterFile = SZZ3


Sim.epma=epma1
Sim.epgpoint=epgpoint1
Sim.eppoint=eppoint1

Sim.l=gaussxx1

Sim.m=gaussdudy1
Sim.n=gaussdudz1


Sim.m1=gaussyy1
Sim.n1=gaussdvdz1

Sim.n2=gausszz1

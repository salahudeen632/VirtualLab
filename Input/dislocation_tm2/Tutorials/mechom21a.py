from types import SimpleNamespace as Namespace
import numpy as N
##########################
######## Meshing #########
##########################

##########################
####### Simulation #######
##########################
Sim = Namespace()

SXX=[]
f=open('/home/s.s.mohamedkunju/VirtualLab/dislocation_tm2/epxx1tu1.txt',"r")
for line in f:
    SXX.append(float(line.strip('\n')))

gaussxx=N.array(SXX)



SYY=[]
f=open('/home/s.s.mohamedkunju/VirtualLab/dislocation_tm2/epyy1tu1.txt',"r")
for line in f:
    SYY.append(float(line.strip('\n')))

gaussyy=N.array(SYY)


SZZ=[]
f=open('/home/s.s.mohamedkunju/VirtualLab/dislocation_tm2/epzz1tu1.txt',"r")
for line in f:
    SZZ.append(float(line.strip('\n')))

gausszz=N.array(SZZ)




SXY=[]
f=open('/home/s.s.mohamedkunju/VirtualLab/dislocation_tm2/dudy1tu1.txt',"r")
for line in f:
    SXY.append(float(line.strip('\n')))

gaussdudy=N.array(SXY)


SXY1=[]
f=open('/home/s.s.mohamedkunju/VirtualLab/dislocation_tm2/dudz1tu1.txt',"r")
for line in f:
    SXY1.append(float(line.strip('\n')))

gaussdudz=N.array(SXY1)





SXZ1=[]
f=open('/home/s.s.mohamedkunju/VirtualLab/dislocation_tm2/dvdz1tu1.txt',"r")
for line in f:
    SXZ1.append(float(line.strip('\n')))

gaussdvdz=N.array(SXZ1)




npt2=len(gaussdvdz)
npt1=int(npt2/8)

f=open('/home/s.s.mohamedkunju/VirtualLab/dislocation_tm2/npt1.txt',"w")
f.write(str(npt1))  
SZZ2=[]
f=open('/home/s.s.mohamedkunju/VirtualLab/dislocation_tm2/npt1.txt',"r")
for line in f:
    SZZ2.append(int(line))

v1=N.array(SZZ2) 





epgpoint=[]
f=open('/home/s.s.mohamedkunju/VirtualLab/dislocation_tm2/epgpointu.txt',"r")
for line in f:
    epgpoint.append(float(line))
epgpoint1=[]
for i in range(v1[0]):
    epgpoint1.append(epgpoint[8*i])




eppoint=[]
f=open('/home/s.s.mohamedkunju/VirtualLab/dislocation_tm2/eppointu.txt',"r")
for line in f:
    eppoint.append(float(line))

eppoint1=[]
for i in range(v1[0]):
    eppoint1.append(eppoint[8*i])

epma=[]
f=open('/home/s.s.mohamedkunju/VirtualLab/dislocation_tm2/epmatu.txt',"r")
for line in f:
    epma.append(float(line))


epma1=[]
for i in range(v1[0]):
    epma1.append(epma[8*i])

gaussxx1=[]
for i in range(v1[0]):
    gaussxx1.append((gaussxx[8*i]+gaussxx[8*i+1]+gaussxx[8*i+2]+gaussxx[8*i+3]+gaussxx[8*i+4]+gaussxx[8*i+5]+gaussxx[8*i+6]+gaussxx[8*i+7])/8)


gaussyy1=[]
for i in range(v1[0]):
    gaussyy1.append((gaussyy[8*i]+gaussyy[8*i+1]+gaussyy[8*i+2]+gaussyy[8*i+3]+gaussyy[8*i+4]+gaussyy[8*i+5]+gaussyy[8*i+6]+gaussyy[8*i+7])/8)


gausszz1=[]
for i in range(v1[0]):
    gausszz1.append((gausszz[8*i]+gausszz[8*i+1]+gausszz[8*i+2]+gausszz[8*i+3]+gausszz[8*i+4]+gausszz[8*i+5]+gausszz[8*i+6]+gausszz[8*i+7])/8)

gaussdudy1=[]
for i in range(v1[0]):
    gaussdudy1.append((gaussdudy[8*i]+gaussdudy[8*i+1]+gaussdudy[8*i+2]+gaussdudy[8*i+3]+gaussdudy[8*i+4]+gaussdudy[8*i+5]+gaussdudy[8*i+6]+gaussdudy[8*i+7])/8)


gaussdudz1=[]
for i in range(v1[0]):
    gaussdudz1.append((gaussdudz[8*i]+gaussdudz[8*i+1]+gaussdudz[8*i+2]+gaussdudz[8*i+3]+gaussdudz[8*i+4]+gaussdudz[8*i+5]+gaussdudz[8*i+6]+gaussdudz[8*i+7])/8)


gaussdvdz1=[]
for i in range(v1[0]):
    gaussdvdz1.append((gaussdvdz[8*i]+gaussdvdz[8*i+1]+gaussdvdz[8*i+2]+gaussdvdz[8*i+3]+gaussdvdz[8*i+4]+gaussdvdz[8*i+5]+gaussdvdz[8*i+6]+gaussdvdz[8*i+7])/8)

Sim.Name = ['ParametricSim'+ str(x) for x in range(v1[0])]

SZZ3=[]

for x in range(v1[0]):
    SZZ3.append('py21')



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


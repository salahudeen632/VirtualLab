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
f=open('/home/salahudeen/temp/flzzcucr.txt',"r")
for line in f:
    flz.append(float(line))

flzz=N.array(flz)

npt2=len(flzz)
     
npt1=int(npt2/4) 
f=open('/home/salahudeen/temp/npt1cucr.txt',"w")
f.write(str(npt1))  
SZZ2=[]
f=open('/home/salahudeen/temp/npt1cucr.txt',"r")
for line in f:
    SZZ2.append(int(line))

v1=N.array(SZZ2) 




flx=[]
f=open('/home/salahudeen/temp/flxxcucr.txt',"r")
for line in f:
    flx.append(float(line))

flxx=N.array(flx)

flx1=[]
for i in range(v1[0]):
    flx1.append(flxx[4*i])
print(flx1)

fly=[]
f=open('/home/salahudeen/temp/flyycucr.txt',"r")
for line in f:
    fly.append(float(line))

flyy=N.array(fly)

fly1=[]
for i in range(v1[0]):
    fly1.append(flyy[4*i])



flz1=[]
for i in range(v1[0]):
    flz1.append(flzz[4*i])



epgpoint=[]
f=open('/home/salahudeen/temp/epgpoincucr.txt',"r")
for line in f:
    epgpoint.append(float(line))

epgpointt=N.array(epgpoint)

epgpoint1=[]
for i in range(v1[0]):
    epgpoint1.append(epgpointt[4*i])


eppoint=[]
f=open('/home/salahudeen/temp/eppoincucr.txt',"r")
for line in f:
    eppoint.append(float(line))

eppointt=N.array(eppoint)

eppoint1=[]
for i in range(v1[0]):
    eppoint1.append(eppointt[4*i])


epma=[]
f=open('/home/salahudeen/temp/epmacucr.txt',"r")
for line in f:
    epma.append(float(line))

epmaa=N.array(epma)

epma1=[]
for i in range(v1[0]):
    epma1.append(epmaa[4*i])



Sim.Name = ['tempametricSim'+ str(x) for x in range(v1[0])]

SZZ3=[]

for x in range(v1[0]):
    SZZ3.append('py32')



Sim.AsterFile = SZZ3


Sim.epma=epma1
Sim.epgpoint=epgpoint1
Sim.eppoint=eppoint1

Sim.bc1=flx1

Sim.bc2=fly1
Sim.bc3=flz1
f=open('/home/salahudeen/temp/ccucr.txt',"w")
f=open('/home/salahudeen/temp/kcucr.txt',"r")
lines=f.readlines()

y1 = [line.strip().split() for line in lines]




epma22=[int(y1[4*x][0]) for x in range(0,v1[0])]
bc11=[float(y1[4*x][1]) for x in range(v1[0])]
bc21=[float(y1[4*x][2]) for x in range(v1[0])]
bc31=[float(y1[4*x][3]) for x in range(v1[0])]

sorted_y, sorted_x,sorted_z,sorted_w = zip(*sorted(zip(epma22, bc11,bc21,bc31)))

Sim.epma22=sorted_y
Sim.bc11=sorted_x
Sim.bc21=sorted_z
Sim.bc31=sorted_w


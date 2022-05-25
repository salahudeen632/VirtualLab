from types import SimpleNamespace as Namespace

##########################
######## Meshing #########
##########################
DD= Namespace()

epgpoint=[]
f=open('/home/s.s.mohamedkunju/case3/disl',"r")
for line in f:
    epgpoint.append(float(line))




eppoint=[]
f=open('/home/s.s.mohamedkunju/case3/prec',"r")
for line in f:
    eppoint.append(float(line))



epma=[]
f=open('/home/s.s.mohamedkunju/case3/irr',"r")
for line in f:
    epma.append(float(line))







DD.Name = ['case'+ str(x) for x in range(20)]

DD.dislocationline = epgpoint
DD.dislocationloop =epma
DD.prec=eppoint
DD.b=[.01,.01,.01,.01,.01,.01,.01,.01,.01,.01]
DD.dim=[50,50,50,50,50,50,50,50,50,50]
DD.temp=[2000,2000,2000,2000,2000,2000,2000,2000,2000,2000]
DD.strainrate=[1e-10,1e-10,1e-10,1e-10,1e-10,1e-10,1e-10,1e-10,1e-10,1e-10]

from types import SimpleNamespace as Namespace

##########################
######## Meshing #########
##########################
DD= Namespace()








DD.Name = ['case'+ str(x) for x in range(20)]

DD.dislocationline = epgpoint
DD.dislocationloop =epma
DD.prec=eppoint
DD.b=[.01,.01,.01,.01,.01,01,.01,.01,.01,.01]
DD.dim=[50,50,50,50,50,50,50,50,50,50]
DD.temp=[500,500,500,500,500,500,500,500,500,500]
DD.strainrate=[1e-10,1e-10,1e-10,1e-10,1e-10,1e-10,1e-10,1e-10,1e-10,1e-10]

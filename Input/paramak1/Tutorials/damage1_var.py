from types import SimpleNamespace as Namespace
Sim = Namespace()


Sim.Name=['microstructure']
Sim.AsterFile =[ 'damage']
Sim.vtk=[1]
Sim.Mesh =[ 'mono1']




DPA= Namespace()



dpa=[0]

DPA.Name=['microstructure']
DPA.dpa=dpa
DPA.days=[1000]
DPA.File=['h']
DPA.Warmour_height_lower=[1.25]
DPA.Warmour_height_upper=[1.75]
DPA.Warmour_width=[2.3]
DPA.Warmour_thickness=[1.2]

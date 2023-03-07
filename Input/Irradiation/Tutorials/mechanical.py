from types import SimpleNamespace as Namespace

# Inputs for finite element mechanical simulation

Sim = Namespace()
Sim.Name = 'microstructure'
Sim.PreAsterFile = 'PreIrrad'
# HTC between coolant and pipe (need Coolant and Pipe properties)
Sim.CreateHTC =True
Sim.Pipe = {'Type':'smooth tube', 'Diameter':0.012, 'Length':0.012}
Sim.Coolant = {'Temperature':80, 'Pressure':3.3, 'Velocity':10}
Sim.AsterFile ='mechanical'
Sim.Mesh ='mono'
Sim.dpa=0
Sim.hd=0

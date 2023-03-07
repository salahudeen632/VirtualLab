from types import SimpleNamespace as Namespace

#Inputs to perform finite element thermal simulation

Sim = Namespace()
Sim.Name = 'microstructure'
Sim.AsterFile ='thermal'
Sim.Mesh ='mono'
Sim.dpa=0
Sim.PreAsterFile = "PreIrrad"
# HTC between coolant and pipe (need Coolant and Pipe properties)
Sim.CreateHTC =True
Sim.Pipe = {'Type':'smooth tube', 'Diameter':0.01, 'Length':0.05}
Sim.Coolant = {'Temperature':80, 'Pressure':3.3, 'Velocity':10}


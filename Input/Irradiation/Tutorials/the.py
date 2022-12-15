from types import SimpleNamespace as Namespace
import numpy as N

Sim = Namespace()

dpa=0
Sim.Name = 'microstructure'
Sim.PreAsterFile = 'PreHIVE'
# HTC between coolant and pipe (need Coolant and Pipe properties)
Sim.CreateHTC =True
Sim.Pipe = {'Type':'smooth tube', 'Diameter':0.01, 'Length':0.05}
Sim.Coolant = {'Temperature':80, 'Pressure':3.3, 'Velocity':10}
Sim.AsterFile ='thermo-mechanical'
Sim.Mesh ='mono'
Sim.dpa=0

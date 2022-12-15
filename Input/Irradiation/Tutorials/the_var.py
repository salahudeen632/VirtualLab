from types import SimpleNamespace as Namespace
import numpy as N
Sim = Namespace()

dpa=[0,1,2,0,1,2,0,1,2]
Sim.Name = ['microstructure','microstructure1','microstructure2','microstructure3','microstructure4','microstructure5','microstructure6','microstructure7','microstructure8']

Sim.PreAsterFile = ['test','test','test','test','test','test','test','test','test']
# HTC between coolant and pipe (need Coolant and Pipe properties)
Sim.CreateHTC =[ True,True,True,True,True,True,True,True,True]
Sim.Pipe = [{'Type':'smooth tube', 'Diameter':0.012, 'Length':0.012},{'Type':'smooth tube', 'Diameter':0.012, 'Length':0.012},{'Type':'smooth tube', 'Diameter':0.012, 'Length':0.012},{'Type':'smooth tube', 'Diameter':0.012, 'Length':0.012},{'Type':'smooth tube', 'Diameter':0.012, 'Length':0.012},{'Type':'smooth tube', 'Diameter':0.012, 'Length':0.012},{'Type':'smooth tube', 'Diameter':0.012, 'Length':0.012},{'Type':'smooth tube', 'Diameter':0.012, 'Length':0.012},{'Type':'smooth tube', 'Diameter':0.012, 'Length':0.012}]
Sim.AsterFile =['thermo_mechanical','thermo_mechanical','thermo_mechanical','thermo_mechanical','thermo_mechanical','thermo_mechanical','thermo_mechanical','thermo_mechanical','thermo_mechanical']
Sim.Mesh =['mono','mono1','mono2','mono3','mono4','mono5','mono6','mono7','mono8']
Sim.dpa=dpa
Sim.Coolant =[{'Temperature':80, 'Pressure':3.3, 'Velocity':10},{'Temperature':80, 'Pressure':3.3, 'Velocity':10},{'Temperature':80, 'Pressure':3.3, 'Velocity':10},{'Temperature':80, 'Pressure':3.3, 'Velocity':10},{'Temperature':80, 'Pressure':3.3, 'Velocity':10},{'Temperature':80, 'Pressure':3.3, 'Velocity':10},{'Temperature':80, 'Pressure':3.3, 'Velocity':10},{'Temperature':80, 'Pressure':3.3, 'Velocity':10},{'Temperature':80, 'Pressure':3.3, 'Velocity':10}]


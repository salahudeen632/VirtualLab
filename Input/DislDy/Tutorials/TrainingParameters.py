from types import SimpleNamespace as Namespace

modelib = Namespace()

modelib.Name = 'microstructure'

modelib.File='DDD'


modelib.dislocationline = 1e14
modelib.dislocationloop = 3e21
modelib.prec=3e21
modelib.b=.01
modelib.dim=15
modelib.temp=1000
modelib.strainrate=1e-10

DPA = Namespace()

DPA.Name = 'microstructure'

DPA.File='mechanical_load_results'

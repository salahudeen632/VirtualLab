import numpy as np
from types import SimpleNamespace as Namespace
Mesh = Namespace()
num_meshes = 25
############ Location ################
Mesh.Hole_X = tuple(round(value, 4) for value in np.linspace(-0.008,0.008,num_meshes))
Mesh.Hole_Y = tuple(round(value, 4) for value in np.linspace(0,0.004,num_meshes))
Mesh.Hole_Z = tuple(round(value, 4) for value in np.linspace(0,0,num_meshes))
Mesh.HoleCentre = list(zip(Mesh.Hole_X,Mesh.Hole_Y,Mesh.Hole_Z))

print(Mesh.HoleCentre)
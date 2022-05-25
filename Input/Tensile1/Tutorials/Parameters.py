from types import SimpleNamespace as Namespace

##########################
######## Meshing #########
##########################
Mesh = Namespace()

# Name under which the mesh will be saved in Meshes directory.
Mesh.Name = 'Notch1'
# Salome python file used to create mesh.
Mesh.File = 'DogBone'

# Geometric Parameters
Mesh.Thickness = 0.003
Mesh.HandleWidth = 0.024
Mesh.HandleLength = 0.024
Mesh.GaugeWidth = 0.012
Mesh.GaugeLength = 0.04
Mesh.TransRad = 0.012
# Optional parameters to add hole to sample
Mesh.HoleCentre = (0.0,0.0)
Mesh.Rad_a = 0.001
Mesh.Rad_b = 0.001

# Meshing Parameters
# Discretisation along edges (1D)
Mesh.Length1D = 0.001
# Discretisation on faces (2D)
Mesh.Length2D = 0.001
# Discretisation on volumes (3D)
Mesh.Length3D = 0.001
# Number of segments for hole circumference
Mesh.HoleSegmentN = 30

##########################
####### Simulation #######
##########################
Sim = Namespace()

# Name under which the simulation results will be saved.
Sim.Name = 'Single'
# The CodeAster command file can be found in Scripts/$SIMULATION.
Sim.AsterFile = 'Tensile'

# The mesh used in the simulation.
Sim.Mesh = 'Notch1'
# Force applied in force controlled analysis.
Sim.Force = 1000000
# Enforced displacement in displacement controlled analysis.
Sim.Displacement = 0.01
# Material specimen is made of. Properties can be found in the 'Materials' directory.
Sim.Materials = 'Tungsten'
Sim.Constitutive = 'linear_elastic' # linear elastic, elastoplastic, viscoelastic etc.

Sim.PostAsterFile = 'ParaVis'


# Track scalar data over dogbnone specimen
Sim.distance = [0.005, 0.010, 0.015]  # distance between the point couples to be tracked
Sim.scalar = ['relative_displacement', 'true_stress', 'true_strain', 'eq_plastic_Strain', 'von_Mises_stress'] # scalars to be tracked
Sim.CaptureTime = 'all'

# plot data
Sim.plot = ['force_displacement', 'force_displacement', 'force_displacement' ]

#plot scalar distribution over top surface
Sim.scalarDistribution = ['true_stress', 'true_strain', 'eq_plastic_Strain', 'von_Mises_stress']

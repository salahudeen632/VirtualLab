from types import SimpleNamespace as Namespace

Paramak = Namespace()
Openmc = Namespace()

Paramak.Name = 'microstructure'
Paramak.Warmour_height_lower=1.25 # Lower height of tungsten block from origin
Paramak.Warmour_height_upper=1.25 # Upper height of tungsten block from origin
Paramak.Warmour_width=2.3 # Width of tungsten monoblock
Paramak.Warmour_thickness=1.2 # Thickness of tungsten monoblock
Paramak.copper_interlayer_radius=.95 # Radius of copper interlayer
Paramak.copper_interlayer_thickness=.2 # Thickness of copper interlayer
Paramak.pipe_radius=.6 # Radius of CuCrZr coolant pipe
Paramak.pipe_thickness=.15 # Thickness of CuCrZr coolant pipe
Paramak.pipe_length=1.2 # Length of cucrzr coolant pipe 
Paramak.pipe_protrusion=.05 # Length of cucrzr coolant pipe between monoblocks
Paramak.dagmc='dagmc.h5m'

Openmc.Name = 'microstructure'
Openmc.Warmour_height_lower=1.25 # Lower height of tungsten block from origin
Openmc.Warmour_height_upper=1.25 # Upper height of tungsten block from origin
Openmc.Warmour_width=2.3 # Width of tungsten monoblock
Openmc.Warmour_thickness=1.2 # Thickness of tungsten monoblock
Openmc.pipe_protrusion=.05 # Length of cucrzr coolant pipe between monoblocks
Openmc.source_location=9.5 # Neutron source location
Openmc.thickness=100 # Mesh size along monoblock thickness
Openmc.height=200 # Mesh size along monoblock height
Openmc.width=200 # Mesh size along monoblock width
Openmc.damage_energy_output='damage_energy_openmc_mesh.vtk'
Openmc.heat_output='heating_openmc_mesh.vtk'
Openmc.dagmc='dagmc.h5m'

	
from types import SimpleNamespace as Namespace

Paramak = Namespace()
Paramak.Name = ['microstructure']
Paramak.Warmour_height_lower=[1.25,]
Paramak.Warmour_height_upper=[1.25]
Paramak.Warmour_width=[2.3]
Paramak.Warmour_thickness=[1.2]
Paramak.copper_interlayer_radius=[.95]
Paramak.copper_interlayer_thickness=[.2]
Paramak.pipe_radius=[.6]
Paramak.pipe_thickness=[.15]
Paramak.dagmc=['dagmc.h5m']
Paramak.pipe_length=[1.2]
Paramak.pipe_protrusion=[.05]

Openmc = Namespace()
Openmc.Name = ['microstructure']
Openmc.Warmour_height_lower=[1.25] # Lower height of tungsten block from origin
Openmc.Warmour_height_upper=[1.25] # Upper height of tungsten block from origin
Openmc.Warmour_width=[2.3] # Width of tungsten monoblock
Openmc.Warmour_thickness=[1.2] # Thickness of tungsten monoblock
Openmc.pipe_protrusion=[.05] # Length of cucrzr coolant pipe between monoblocks
Openmc.source_location=[9.5] # Neutron source location
Openmc.thickness=[100] # Mesh size along monoblock thickness
Openmc.height=[200] # Mesh size along monoblock height
Openmc.width=[200] # Mesh size along monoblock width
Openmc.damage_energy_output=['damage_energy_openmc_mesh.vtk']
Openmc.heat_output=['heating_openmc_mesh.vtk']
Openmc.dagmc=['dagmc.h5m']

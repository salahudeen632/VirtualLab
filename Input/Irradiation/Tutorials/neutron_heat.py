from types import SimpleNamespace as Namespace

Paramak = Namespace()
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

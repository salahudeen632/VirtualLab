from types import SimpleNamespace as Namespace

# Inputs to convert damage energy values from neutronics simulation to finite element element mesh

Sim = Namespace()
Sim.Name=['microstructure']
Sim.AsterFile =[ 'damage']
Sim.vtk=[0] # VTK file format from neutronics simulation
Sim.Mesh =['mono']
Sim.width_mesh=[100] # Mesh size along the width used from neutronics simulation
Sim.height_mesh=[100] # Mesh size along the height used from neutronics simulation
Sim.thic_mesh=[50] # Mesh size along the thickness used from neutronics simulation


dpa=[0] # Extension of Filenames for dpa calculated for different days
DPA= Namespace()
DPA.Name=['microstructure']
DPA.dpa=dpa

DPA.Cluster_tu=[15] # Number of clusters for tungsten
DPA.Cluster_cu=[10] # Number of clusters for copper
DPA.Cluster_cucrzr=[10] # Number of clusters for cucrzr
DPA.fusion_power=[1.5e5] # fusion power in Watts
DPA.days=[100] # Number of days
DPA.File=[('dpa_calc','dpa_calculation')] # Code for converting damage energy to dpa
DPA.Warmour_height_lower=[1.15]  # lower height of monoblock from origin
DPA.Warmour_height_upper=[1.15] # Upper height of monoblock from origin
DPA.Warmour_width=[2.3] # Width of monoblock 
DPA.Warmour_thickness=[1.2] # Thickness of monoblock 
DPA.width_mesh=[100] # Mesh size along the width used from neutronics simulation
DPA.height_mesh=[100] # Mesh size along the height used from neutronics simulation
DPA.thic_mesh=[50] # Mesh size along the thickness used from neutronics simulation

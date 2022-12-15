from types import SimpleNamespace as Namespace

# Inputs to convert damage energy values from neutronics simulation to finite element element mesh

Sim = Namespace()
Sim.Name=['microstructure','microstructure1','microstructure2','microstructure3','microstructure4','microstructure5','microstructure6','microstructure7','microstructure8']
Sim.AsterFile =[ 'damage','damage','damage','damage','damage','damage','damage','damage','damage']
Sim.vtk=[0,1,2,0,1,2,0,1,2] # VTK file format from neutronics simulation
Sim.Mesh =['mono','mono1','mono2','mono3','mono4','mono5','mono6','mono7','mono8']
Sim.width_mesh=[200,200,200,200,200,200,200,200,200] # Mesh size along the width used from neutronics simulation
Sim.height_mesh=[200,200,200,250,250,250,280,280,280] # Mesh size along the height used from neutronics simulation
Sim.thic_mesh=[100,100,100,100,100,100,100,100,100] # Mesh size along the thickness used from neutronics simulation


# Inputs to convert damage energy values to displacement per atom (dpa)

dpa=[0,1,2,0,1,2,0,1,2] # Extension of Filenames for dpa calculated for different days
DPA= Namespace()
DPA.Name=['microstructure','microstructure1','microstructure2','microstructure3','microstructure4','microstructure5','microstructure6','microstructure7','microstructure8']
DPA.dpa=dpa
DPA.Cluster_tu=[15,15,15,15,15,15,15,15,15] # Number of clusters for tungsten
DPA.Cluster_cu=[10,10,10,10,10,10,10,10,10] # Number of clusters for copper
DPA.Cluster_cucrzr=[10,10,10,10,10,10,10,10,10] # Number of clusters for cucrzr
DPA.fusion_power=[1.5e5,1.5e5,1.5e5,1.5e5,1.5e5,1.5e5,1.5e5,1.5e5,1.5e5] # fusion power in Watts
DPA.days=[0,100,1000,0,100,1000,0,100,1000] # Number of days
DPA.File=['dpa_calc','dpa_calc','dpa_calc','dpa_calc','dpa_calc','dpa_calc','dpa_calc','dpa_calc','dpa_calc'] # Code for converting damage energy to dpa
DPA.Warmour_height_lower=[1.25,1.25,1.25,1.25,1.25,1.25,1.25,1.25,1.25]  # lower height of monoblock from origin
DPA.Warmour_height_upper=[1.25,1.25,1.25,1.75,1.75,1.75,2,2,2] # Upper height of monoblock from origin
DPA.Warmour_width=[2.3,2.3,2.3,2.3,2.3,2.3,2.3,2.3,2.3] # Width of monoblock 
DPA.Warmour_thickness=[1.2,1.2,1.2,1.2,1.2,1.2,1.2,1.2,1.2] # Thickness of monoblock 
DPA.width_mesh=[200,200,200,200,200,200,200,200,200] # Mesh size along the width used from neutronics simulation
DPA.height_mesh=[200,200,200,250,250,250,280,280,280] # Mesh size along the height used from neutronics simulation
DPA.thic_mesh=[100,100,100,100,100,100,100,100,100] # Mesh size along the thickness used from neutronics simulation


	
from types import SimpleNamespace as Namespace

Paramak = Namespace()
Paramak.Name = ['microstructure','microstructure1','microstructure2','microstructure3','microstructure4','microstructure5','microstructure6','microstructure7','microstructure8']
Paramak.File=['neutronics','neutronics','neutronics','neutronics','neutronics','neutronics','neutronics','neutronics','neutronics']
Paramak.Warmour_height_lower=[1.25,1.25,1.25,1.25,1.25,1.25,1.25,1.25,1.25]
Paramak.Warmour_height_upper=[1.25,1.25,1.25,1.75,1.75,1.75,2,2,2]
Paramak.Warmour_width=[2.3,2.3,2.3,2.3,2.3,2.3,2.3,2.3,2.3]
Paramak.Warmour_thickness=[1.2,1.2,1.2,1.2,1.2,1.2,1.2,1.2,1.2]
Paramak.copper_interlayer_radius=[.95,.95,.95,.95,.95,.95,.95,.95,.95]
Paramak.copper_interlayer_thickness=[.2,.2,.2,.2,.2,.2,.2,.2,.2]
Paramak.pipe_radius=[.6,.6,.6,.6,.6,.6,.6,.6,.6]
Paramak.pipe_thickness=[.15,.15,.15,.15,.15,.15,.15,.15,.15]
Paramak.source_location=[9.5,9.5,9.5,10,10,10,10.25,10.25,10.25]
Paramak.vtk=[0,1,2,0,1,2,0,1,2]
Paramak.thickness=[100,100,100,100,100,100,100,100,100]
Paramak.height=[200,200,200,250,250,250,280,280,280]
Paramak.width=[200,200,200,200,200,200,200,200,200]
Paramak.pipe_length=[1.2,1.2,1.2,1.2,1.2,1.2,1.2,1.2,1.2]
Paramak.pipe_protrusion=[.05,.05,.05,.05,.05,.05,.05,.05,.05]

Mesh = Namespace()
Mesh.Name = ['mono','mono1','mono2','mono3','mono4','mono5','mono6','mono7','mono8']
Mesh.File = ['monoblock','monoblock','monoblock','monoblock','monoblock','monoblock','monoblock','monoblock','monoblock']
Mesh.pipe_protrusion = [.05,.05,.05,.05,.05,.05,.05,.05,.05]
Mesh.Warmour_height_lower=[1.25,1.25,1.25,1.25,1.25,1.25,1.25,1.25,1.25]
Mesh.Warmour_height_upper=[1.25,1.25,1.25,1.25,1.25,1.25,1.25,1.25,1.25]
Mesh.Warmour_width=[2.3,2.3,2.3,2.3,2.3,2.3,2.3,2.3,2.3]
Mesh.Warmour_thickness=[1.2,1.2,1.2,1.2,1.2,1.2,1.2,1.2,1.2]
Mesh.copper_interlayer_thickness=[.2,.2,.2,.2,.2,.2,.2,.2,.2]
Mesh.pipe_radius=[.6,.6,.6,.6,.6,.6,.6,.6,.6]
Mesh.pipe_thickness=[.15,.15,.15,.15,.15,.15,.15,.15,.15]
Mesh.mesh_size=[10,10,10,10,10,10,10,10,10]
Mesh.prot_mesh=[1,1,1,1,1,1,1,1,1]
Mesh.arm_ext=[0,0,0,.5,.5,.5,.75,.75,.75]
Mesh.seg_diag=[4,4,4,4,4,4,4,4,4]

Sim = Namespace()
Sim.Name=['microstructure','microstructure1','microstructure2','microstructure3','microstructure4','microstructure5','microstructure6','microstructure7','microstructure8']
Sim.AsterFile = ['neutron_heating','neutron_heating','neutron_heating','neutron_heating','neutron_heating','neutron_heating','neutron_heating','neutron_heating','neutron_heating']
Sim.Mesh = ['mono','mono1','mono2','mono3','mono4','mono5','mono6','mono7','mono8']
Sim.vtk=  [0,1,2,0,1,2,0,1,2]
Sim.width_mesh=[200,200,200,200,200,200,200,200,200]
Sim.height_mesh=[200,200,200,250,250,250,280,280,280]
Sim.thic_mesh=[100,100,100,100,100,100,100,100,100]




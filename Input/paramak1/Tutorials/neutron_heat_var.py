from types import SimpleNamespace as Namespace


Paramak = Namespace()
Paramak.Name = ['microstructure']
Paramak.File=['cad']

Mesh = Namespace()
Mesh.Name = ['mono1']
Mesh.File = ['monoblock']
Mesh.pipe_protrusion = [.5]
Mesh.Mesh_name=[1]
Mesh.Warmour_height_lower=[1.25]
Mesh.Warmour_height_upper=[1.75]
Mesh.Warmour_width=[2.3]
Mesh.Warmour_thickness=[1.2]

Mesh.copper_interlayer_thickness=[.2]
Mesh.pipe_radius=[.6]
Mesh.pipe_thickness=[.15]
Mesh.mesh_size=[10]

Mesh.prot_mesh=[1]

Sim = Namespace()
Sim.Name=['microstructure']
Sim.AsterFile = ['neutron_heating']
Sim.Mesh = ['mono1']
Sim.vtk=  [1]
Sim.Mesh_name=[1]
Paramak.Warmour_height_lower=[1.25]
Paramak.Warmour_height_upper=[1.75]
Paramak.Warmour_width=[2.3]
Paramak.Warmour_thickness=[1.2]
Paramak.copper_interlayer_radius=[.95]
Paramak.copper_interlayer_thickness=[.2]
Paramak.pipe_radius=[.6]
Paramak.pipe_thickness=[.15]
Paramak.source_location=[10]
Paramak.vtk=[1]
Paramak.thickness=[50]
Paramak.height=[100]
Paramak.width=[100]

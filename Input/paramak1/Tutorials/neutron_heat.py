from types import SimpleNamespace as Namespace


Mesh = Namespace()
Mesh.Name = 'mono'
Mesh.File = 'monoblock'
Mesh.pipe_protrusion = .5

Mesh.Warmour_height_lower=1.25
Mesh.Warmour_height_upper=1.75
Mesh.Warmour_width=2.3
Mesh.Warmour_thickness=1.2
Mesh.Mesh_name=1
Mesh.copper_interlayer_thickness=.2
Mesh.pipe_radius=.6
Mesh.pipe_thickness=.15
Mesh.mesh_size=10

Mesh.prot_mesh=1

Sim = Namespace()
Sim.Name='microstructure'
Sim.AsterFile = 'neutron_heating'
Sim.Mesh = 'mono'
Sim.vtk=1
Sim.Mesh_name=1
Paramak = Namespace()
Paramak.Name = 'microstructure'
Paramak.File='cad'
Paramak.Warmour_height_lower=1
Paramak.Warmour_height_upper=1
Paramak.Warmour_width=1
Paramak.Warmour_thickness=1
Paramak.copper_interlayer_radius=1
Paramak.copper_interlayer_thickness=1
Paramak.pipe_radius=1
Paramak.pipe_thickness=1
Paramak.source_location=1
Paramak.vtk=1
Paramak.thickness=1
Paramak.height=1
Paramak.width=1

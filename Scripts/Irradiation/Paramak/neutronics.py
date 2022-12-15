
import shutil
import os
import sys
sys.dont_write_bytecode=True
import os

from subprocess import Popen

def cadparamak(VL,ParamakDict):
	Parameters = ParamakDict["Parameters"]
	# Creation of CAD model for neutronics simulation 
	Stat01 = "#!/bin/bash\n" + \
		"import paramak\n" + \
		"import os\n" + \
		'# Create outer circle of copper interlayer with the thickness of tungsten monoblock \n' + \
		"rotated_circle = paramak.ExtrudeCircleShape(\n" + \
		"points=[(0, 0),], radius={}, distance={}, workplane='XZ', name='part0.stl',)	\n".format(getattr(Parameters,"copper_interlayer_radius",None),getattr(Parameters,"Warmour_thickness",None))+\
		'# Create tungsten armour block \n' + \
		'tungsten_armour = paramak.ExtrudeStraightShape(\n'+ \
    			'points=[\n'+ \
       			'	 (-{}/2, -{}),\n'.format(getattr(Parameters,'Warmour_width',None),getattr(Parameters,'Warmour_height_lower',None))+\
        		'	({}/2, -{}),\n'.format(getattr(Parameters,'Warmour_width',None),getattr(Parameters,'Warmour_height_lower',None))+\
       			'	 ({}/2, {}),\n'.format(getattr(Parameters,'Warmour_width',None),getattr(Parameters,'Warmour_height_upper',None))+\
        		'	(-{}/2, {}),\n'.format(getattr(Parameters,'Warmour_width',None),getattr(Parameters,'Warmour_height_upper',None))+\
   			'	 ],\n'+ \
   			 'distance={},\n'.format(getattr(Parameters,'Warmour_thickness',None))+\
   			 'color=(0.5, 0.5, 0.5),\n'+ \
   			 'cut=rotated_circle,\n'+ \
   			 'name="tungsten_armour",\n'+ \
			')\n'+ \
		'# Create copper interlayer block \n' + \
		'copper_interlayer = paramak.RotateStraightShape(\n'+ \
    		'points=[\n'+ \
    		 '({}+{}, -{}/2),\n'.format(getattr(Parameters,'pipe_radius',None),getattr(Parameters,'pipe_thickness',None),getattr(Parameters,'Warmour_width',None))+\
      		  '({}+{}+{}, -{}/2),\n'.format(getattr(Parameters,'pipe_radius',None),getattr(Parameters,'pipe_thickness',None),getattr(Parameters,'copper_interlayer_thickness',None),getattr(Parameters,'Warmour_width',None))+\
      		  '({}+{}+{}, {}/2),\n'.format(getattr(Parameters,'pipe_radius',None),getattr(Parameters,'pipe_thickness',None),getattr(Parameters,'copper_interlayer_thickness',None),getattr(Parameters,'Warmour_width',None))+\
      		  '({}+{}, {}/2),\n'.format(getattr(Parameters,'pipe_radius',None),getattr(Parameters,'pipe_thickness',None),getattr(Parameters,'Warmour_width',None))+\
    		'	],	\n'+ \
   		'	 color=(0.5, 0, 0),\n'+ \
   		'	 workplane="XY",\n'+ \
   		'	 rotation_angle=360,\n'+ \
   		'	 name="copper_interlayer",\n'+ \
		'	)\n'+ \
		'# Create CuCrZr coolant pipe\n' + \
		'CuCrZr_pipe = paramak.RotateStraightShape(\n'+ \
    		'	points=[\n'+ \
       		'	 ({}, (-{}/2)-{}),\n'.format(getattr(Parameters,'pipe_radius',None),getattr(Parameters,'pipe_length',None),getattr(Parameters,'pipe_protrusion',None))+\
        	'	({}+{}, (-{}/2)-{}),\n'.format(getattr(Parameters,'pipe_radius',None),getattr(Parameters,'pipe_thickness',None),getattr(Parameters,'pipe_length',None),getattr(Parameters,'pipe_protrusion',None))+\
        	'	({}+{}, ({}/2)+{}),\n'.format(getattr(Parameters,'pipe_radius',None),getattr(Parameters,'pipe_thickness',None),getattr(Parameters,'pipe_length',None),getattr(Parameters,'pipe_protrusion',None))+\
        	'	({}, ({}/2)+{}),\n'.format(getattr(Parameters,'pipe_radius',None),getattr(Parameters,'pipe_length',None),getattr(Parameters,'pipe_protrusion',None))+\
   		'	 ],\n'+ \
   		'	 color=(0, 0, 0.5),\n'+ \
   		'	 workplane="XY",\n'+ \
   		'	 rotation_angle=360,\n'+ \
   		'	 name="CuCrZr_pipe",\n'+ \
		'	)\n'+ \
		'# Combine tungsten armour, copper interlayer, CuCrZr coolant pipe \n' + \
		'my_reactor = paramak.Reactor([tungsten_armour, copper_interlayer, CuCrZr_pipe])\n'+ \
		'# Create dagmc format of cad model for neutronics simulation \n' + \
		'# Mesh size for dagmc is selected \n' + \
		"my_reactor.export_dagmc_h5m(filename='{}/dagmc.h5m', min_mesh_size=.001, max_mesh_size=.1)\n".format(ParamakDict['PREdd1'])
	with open('{}/neutronics_cad.py'.format(ParamakDict['PREdd1']),'w+') as f:
	        f.write(Stat01)
	cmd = "singularity exec /scratch/s.s.mohamedkunju/paramak.sif python {}/neutronics_cad.py".format(ParamakDict['PREdd1'])
	process = Popen([cmd],stdout=sys.stdout, stderr=sys.stderr,shell='TRUE',cwd=ParamakDict['PREdd1'])
	process.wait()
	# Set-up and perform neutronics simulation
	Stat02 = "#!/bin/bash\n" + \
		"import math\n" + \
		"import os\n" + \
		"import re\n" + \
		"import openmc\n" + \
		"import numpy as np\n" + \
		"from pint import UnitRegistry\n" + \
		"ureg = UnitRegistry()\n" + \
		"import numpy as N\n" + \
		"import openmc_dagmc_wrapper as odw\n" + \
		"import openmc_data_downloader as odd\n" + \
		"import openmc_tally_unit_converter as opp\n" + \
		"from openmc_mesh_tally_to_vtk.utils import _get_mesh_from_tally\n" + \
		"from openmc_mesh_tally_to_vtk.utils import _find_coords_of_mesh\n" + \
		"from openmc_mesh_tally_to_vtk.utils import _write_vtk\n" + \
		'# Assign material properties for tungsten armour, copper interlayer, CuCrZr coolant pipe \n' + \
		'w = openmc.Material(name="w")\n' + \
		'w.add_element("W", 1)\n' + \
		'w.set_density("g/cc", 19.3)\n' + \
		'cucrzr = openmc.Material(name="cu")\n' + \
		'cucrzr.add_element("Cr", 0.012)\n' + \
		'cucrzr.add_element("Zr", 0.0007)\n' + \
		'cucrzr.set_density("g/cc", 8.96)\n' + \
		'copper = openmc.Material(name="copper")\n' + \
		'copper.add_element("copper", 1)\n' + \
		'copper.set_density("g/cc", 8.96)\n' + \
		'# Create a sphere around the geometry to fill vacuum \n' + \
                'vac_surf = openmc.Sphere(r=10000, surface_id=9999, boundary_type="vacuum")\n' + \
                '# specifies the region  inside the vacuum surfaces\n' + \
                'region = -vac_surf\n' + \
		'# Open dagmc model in OpenMC \n' + \
		'dag_univ = openmc.DAGMCUniverse("{}/dagmc.h5m")\n'.format(ParamakDict["PREdd1"]) + \
		'containing_cell = openmc.Cell(cell_id=9999,region=region, fill=dag_univ)\n' + \
		'geometry = openmc.Geometry(root=[containing_cell])\n' + \
		'# Assign neutron source \n' + \
		'my_source = openmc.Source()\n' + \
		'# sets the location of the source to x=0 y=0 z=0\n' + \
		'my_source.space = openmc.stats.Point((0, 0, {}))\n'.format(getattr(Parameters,'source_location',None))+\
		'# sets the direction to isotropic\n' + \
		'my_source.angle = openmc.stats.Isotropic()\n' + \
		'# sets the energy distribution to 100% 14MeV neutrons\n' + \
		'my_source.energy = openmc.stats.Discrete([14e6], [1])\n' + \
		'# this links the material tags in the dagmc h5m file with materials.\n' + \
		'# these materials are input as strings so they will be looked up in the\n' + \
		'# neutronics material maker package\n' + \
		'materials = odw.Materials(\n' + \
    		'	h5m_filename="dagmc.h5m",\n' + \
    		'	correspondence_dict={\n' + \
        	'		"CuCrZr_pipe": cucrzr,\n' + \
        	'		"tungsten_armour":w,\n' + \
        	'		"copper_interlayer": copper,\n' + \
   		'	 	},\n' + \
		')\n' + \
		'# Set the number of neutrons emitted from the source in batches \n' + \
		'settings = openmc.Settings()\n' + \
		'settings.batches = 500\n' + \
		'settings.particles = 100000\n' + \
		'settings.inactive = 0\n' + \
		'settings.run_mode = "fixed source"\n' + \
		'settings.source = my_source\n' + \
		'# adds a tally to record the heat deposited and damage energy in entire geometry\n' + \
		'cell_tally = openmc.Tally(name="heating")\n' + \
		'cell_tally.scores = ["heating"]\n' + \
		'cell_tally1 = openmc.Tally(name="damage-energy")\n' + \
		'cell_tally1.scores = ["damage-energy"]\n' + \
		'# creates a mesh that covers the geometry\n' + \
		'mesh = openmc.RegularMesh()\n' + \
		'mesh.dimension = [{}, {}, {}]\n'.format(getattr(Parameters,'width',None),getattr(Parameters,'thickness',None),getattr(Parameters,'height',None))+\
   		'mesh.lower_left = [-{}/2, (-{}/2)-{}, -{}] \n'.format(getattr(Parameters,'Warmour_width',None),getattr(Parameters,'Warmour_thickness',None),getattr(Parameters,'pipe_protrusion',None),getattr(Parameters,'Warmour_height_lower',None))+\
		'mesh.upper_right = [{}/2, ({}/2)+{}, {}]\n'.format(getattr(Parameters,'Warmour_width',None),getattr(Parameters,'Warmour_thickness',None),getattr(Parameters,'pipe_protrusion',None),getattr(Parameters,'Warmour_height_upper',None))+\
		'# makes a mesh tally using the previously created mesh and records heating and damage energy on the mesh\n' + \
		'mesh_tally = openmc.Tally(name="heating_on_mesh")\n' + \
		'mesh_filter = openmc.MeshFilter(mesh)\n' + \
		'mesh_tally.filters = [mesh_filter]\n' + \
		'mesh_tally.scores = ["heating"]\n' + \
		'mesh_tally1 = openmc.Tally(name="damage-energy_on_mesh")\n' + \
		'mesh_filter1 = openmc.MeshFilter(mesh)\n' + \
		'mesh_tally1.filters = [mesh_filter1]\n' + \
		'mesh_tally1.scores = ["damage-energy"]\n' + \
		'# groups the two tallies\n' + \
		'tallies = openmc.Tallies([mesh_tally,mesh_tally1])\n' + \
		'# Choose the nuclear librarary  \n' + \
		'odd.just_in_time_library_generator(\n' + \
		'destination="{}",\n'.format(ParamakDict["PREdd1"])+\
    		"libraries='ENDFB-7.1-NNDC',\n"+ \
    		'materials=materials\n' + \
		')\n' + \
		'# builds the openmc model\n' + \
		'my_model = openmc.Model(\n' + \
    		'materials=materials, geometry=geometry, settings=settings, tallies=tallies\n' + \
		')\n' + \
		'# starts the simulation\n' + \
		'my_model.run(cwd="{}" )\n'.format(ParamakDict["PREdd1"]) + \
		'from openmc_mesh_tally_to_vtk import write_mesh_tally_to_vtk\n' + \
		'# open the results file using statepoint file (sp)\n' + \
		'sp = openmc.StatePoint("{}/statepoint.500.h5")\n'.format(ParamakDict["PREdd1"]) + \
		'my_tally = sp.get_tally(name="heating_on_mesh")\n'+ \
		'damage_mesh_tally = sp.get_tally(name="damage-energy_on_mesh")\n'+ \
		'# Results saved in VTK format for damage-energy \n' + \
		'write_mesh_tally_to_vtk(\n'+ \
    		'tally=damage_mesh_tally,\n'+ \
    		'filename="{}/damage-energy_openmc_mesh.vtk")\n'.format(ParamakDict["PREdd1"])+\
		'# this finds the number of neutrons emitted per second by a 1.5e5W fusion DT plasma\n'+\
		'source_strength = opp.find_source_strength(\n'+ \
    		'fusion_energy_per_second_or_per_pulse=1.5e5, reactants="DT"\n'+ \
		')\n'+ \
		'# Convert the heating tallied to watts/meter**3 \n'+ \
		'result,error = opp.process_tally(\n'+ \
    		'tally=my_tally,\n'+ \
	        'source_strength=source_strength,  # number of neutrons per second emitted by the source\n'+ \
    		'required_units = "watts / meter **3"\n'+\
		')\n'+ \
 		'tally3 = np.array(result)\n'+ \
		'print((result))\n'+ \
		'mesh1 = _get_mesh_from_tally(my_tally)\n'+ \
    		'xs, ys, zs = _find_coords_of_mesh(mesh1)\n'+ \
		 '# Results saved in VTK format for heating \n' + \
    		'output_filename = _write_vtk(\n'+ \
       		'xs=xs,\n'+ \
        	'	ys=ys,\n'+ \
        	'	zs=zs,\n'+ \
        	'	tally_data=result,\n'+ \
        	'	filename="{}/heating_openmc_mesh.vtk"\n'.format(ParamakDict["PREdd1"])+ \
   		')\n'
	with open('{}/neutronics_simulation.py'.format(ParamakDict['PREdd1']),'w+') as f:
	        f.write(Stat02) 
	cmd = "singularity exec --cleanenv /scratch/s.s.mohamedkunju/openmc.sif python {}/neutronics_simulation.py".format(ParamakDict['PREdd1'])
	process = Popen([cmd],stdout=sys.stdout, stderr=sys.stderr,shell='TRUE',cwd=ParamakDict['PREdd1'])
	process.wait()
        # Post-process for neutronics simulation
	Stat03 = 'import sys\n'+\
		 'import os\n'+\
		 'import paraview\n'+\
		 'from paraview.simple import *\n'+\
		 '# Read the VTK files\n' + \
		 "heating_openmc_meshvtk = LegacyVTKReader(FileNames=['{}/heating_openmc_mesh.vtk'])\n".format(ParamakDict['PREdd1'])+\
       		 "damagenergy_openmc_meshvtk = LegacyVTKReader(FileNames=['{}/damage-energy_openmc_mesh.vtk'])\n".format(ParamakDict['PREdd1'])+\
		 "transform1 = Transform(Input=heating_openmc_meshvtk)\n"+\
		 "transform2 = Transform(Input=damagenergy_openmc_meshvtk)\n"+\
		 "transform1.Transform = 'Transform'\n"+\
		 "transform2.Transform = 'Transform'\n"+\
		 '# Convert cm to mm \n' + \
		 "transform1.Transform.Scale = [10.0, 10.0, 10.0]\n"+\
		 "transform2.Transform.Scale = [10.0, 10.0, 10.0]\n"+\
		 '# Obtain the cell centers and save in VTK format\n' + \
	         "cellCenters1 = CellCenters(Input=transform1)\n"+\
		 "cellCenters2 = CellCenters(Input=transform2)\n"+\
		 "SaveData('heating_openmc_mesh_pv'+str({})+'.vtk', proxy=transform1,FileType='Ascii')\n".format(getattr(Parameters,'vtk',None))+\
		 "SaveData('damage_openmc_mesh_pv'+str({})+'.vtk', proxy=transform2,FileType='Ascii')\n".format(getattr(Parameters,'vtk',None))+\
		 "SaveData('{}'+'/'+ 'damage-energy_openmc'+str({})+'.vtk', proxy=cellCenters2,FileType='Ascii')\n".format(ParamakDict['CALC_DIR'],getattr(Parameters,'vtk',None))+\
		 "SaveData('{}'+'/'+ 'heating_openmc'+str({})+'.vtk', proxy=cellCenters1, FileType='Ascii')\n".format(ParamakDict['CALC_DIR'],getattr(Parameters,'vtk',None))
		 
	with open('{}/neutronics_paraview.py'.format(ParamakDict['PREdd1']),'w+') as f:
	        f.write(Stat03)
	cmd = "singularity exec --cleanenv /scratch/s.s.mohamedkunju/paraview.sif python {}/neutronics_paraview.py".format(ParamakDict['PREdd1'])
	process = Popen([cmd],stdout=sys.stdout, stderr=sys.stderr,shell='TRUE',cwd=ParamakDict['PREdd1'])
	process.wait()

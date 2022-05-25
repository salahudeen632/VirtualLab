import sys
sys.dont_write_bytecode=True
import numpy as np
import os
from types import SimpleNamespace
from Scripts.Common.VLFunctions import VerifyParameters

'''
This script generates a 'dog bone' sample using the SALOME software package.
This sample is commonly used to perform tensile tests, which can also be carried out
as part of the VirtualLab package. An optional hole can be included in the sample.
An image of the dog bone sample and reference to variable names can be found in:
https://gitlab.com/ibsim/media/-/blob/master/images/VirtualLab/DogBone.png

The function 'Example' contains the variables and values required to generate a
mesh.
'''


'''
This script generates a 'dog bone' sample using the SALOME software package.
This sample is commonly used to perform tensile tests, which can also be carried out
as part of the VirtualLab package. An optional hole can be included in the sample.
An image of the dog bone sample and reference to variable names can be found in:
https://gitlab.com/ibsim/media/-/blob/master/images/VirtualLab/DogBone.png

The function 'Example' contains the variables and values required to generate a
mesh.
'''

def Example():
	'''
	Example parameter values.
	'''
	Parameters = SimpleNamespace(Name='Test')
	# === Geometrical dimensions ===
	Parameters.Thickness = 0.003
	Parameters.HandleWidth = 0.036
	Parameters.HandleLength = 0.024
	Parameters.GaugeWidth = 0.012
	Parameters.GaugeLength = 0.04
	Parameters.Transpipe_radius = 0.012
	Parameters.HoleCentre = (0.00,0.00)
	Parameters.pipe_radius_a = 0.001
	Parameters.pipe_radius_b = 0.0005

	# === Mesh sizes ===
	Parameters.HoleSegmentN = 50
	Parameters.Length1D = 0.002
	Parameters.Length2D = 0.002
	Parameters.Length3D = 0.002

	return Parameters

def Verify(Parameters):
	''''
	Verify that the parameters set in Parameters_Master and/or Parameters_Var
	are suitable to create the mesh.
	These can either be a warning or an error
	'''
	error, warning = [],[]

	# =============================================================
	# Check Variables are defined in the parameters


	return error,warning

def Create(Parameters):
	from salome.geom import geomBuilder
	from salome.smesh import smeshBuilder
	import  SMESH
	import salome_version
	from Scripts.Common.VLPackages.Salome import SalomeFunc

	if salome_version.getVersions()[0] < 9:
		import salome
		theStudy = salome.myStudy
		geompy = geomBuilder.New(theStudy)
		smesh = smeshBuilder.New(theStudy)
	else :
		geompy = geomBuilder.New()
		smesh = smeshBuilder.New()


	

	geompy = geomBuilder.New()
	Warmour_thickness1=(getattr(Parameters,"Warmour_thickness",None))
	Warmour_thickness=10*Warmour_thickness1
	O = geompy.MakeVertex(0, 0, 0)
	OX = geompy.MakeVectorDXDYDZ(1, 0, 0)
	OY = geompy.MakeVectorDXDYDZ(0, 1, 0)
	OZ = geompy.MakeVectorDXDYDZ(0, 0, 1)
	center = geompy.MakeVertex(0, -Warmour_thickness/2, 0)
	center1 = geompy.MakeVertex(0, -Warmour_thickness/2, 0)
	pipe_radius1=(getattr(Parameters,"pipe_radius",None))
	pipe_radius=10*pipe_radius1
	height1=10*(getattr(Parameters,"Warmour_height_upper",None))
	height2=10*(getattr(Parameters,"Warmour_height_lower",None))
	width=(10/2)*(getattr(Parameters,"Warmour_width",None))
	pipe_thickness=10*(getattr(Parameters,"pipe_thickness",None))
	pipe_protrusion=(getattr(Parameters,"pipe_protrusion",None))
	copper_interlayer_thickness=10*(getattr(Parameters,"copper_interlayer_thickness",None))
	mesh_size=(getattr(Parameters,"mesh_size",None))
	prot_mesh=(getattr(Parameters,"prot_mesh",None))
	pipe_inner_1 = geompy.MakeVertex(0, -Warmour_thickness/2, pipe_radius)
	pipe_inner_2 = geompy.MakeVertex(pipe_radius, -Warmour_thickness/2, 0)
	pipe_inner_3 = geompy.MakeVertex(0, -Warmour_thickness/2, -pipe_radius)
	pipe_inner_4 = geompy.MakeVertex(-pipe_radius, -Warmour_thickness/2, 0)

	Arc_pipe_inner_1 = geompy.MakeArcCenter(center,pipe_inner_1, pipe_inner_2,False)
	pipe_center_1 = geompy.MakeVertexOnCurve(Arc_pipe_inner_1, 0.5, True)

	Arc_pipe_inner_2 = geompy.MakeArcCenter(center,pipe_inner_2, pipe_inner_3,False)
	pipe_center_2 = geompy.MakeVertexOnCurve(Arc_pipe_inner_2, 0.5, True)


	Arc_pipe_inner_3 = geompy.MakeArcCenter(center,pipe_inner_3, pipe_inner_4,False)
	pipe_center_3 = geompy.MakeVertexOnCurve(Arc_pipe_inner_3, 0.5, True)

	Arc_pipe_inner_4 = geompy.MakeArcCenter(center,pipe_inner_4, pipe_inner_1,False)
	pipe_center_4 = geompy.MakeVertexOnCurve(Arc_pipe_inner_4, 0.5, True)


	pipe_outer_1 = geompy.MakeVertex(0, -Warmour_thickness/2, pipe_radius+pipe_thickness)
	pipe_outer_2 = geompy.MakeVertex(pipe_radius+pipe_thickness, -Warmour_thickness/2, 0)
	pipe_outer_3 = geompy.MakeVertex(0, -Warmour_thickness/2, -(pipe_radius+pipe_thickness))
	pipe_outer_4 = geompy.MakeVertex(-(pipe_radius+pipe_thickness), -Warmour_thickness/2, 0)

	Arc_pipe_outer_1 = geompy.MakeArcCenter(center,pipe_outer_1, pipe_outer_2,False)
	pipe_center_outer_1 = geompy.MakeVertexOnCurve(Arc_pipe_outer_1, 0.5, True)

	Arc_pipe_outer_2 = geompy.MakeArcCenter(center,pipe_outer_2, pipe_outer_3,False)
	pipe_center_outer_2 = geompy.MakeVertexOnCurve(Arc_pipe_outer_2, 0.5, True)


	Arc_pipe_outer_3 = geompy.MakeArcCenter(center,pipe_outer_3, pipe_outer_4,False)
	pipe_center_outer_3 = geompy.MakeVertexOnCurve(Arc_pipe_outer_3, 0.5, True)

	Arc_pipe_outer_4 = geompy.MakeArcCenter(center,pipe_outer_4, pipe_outer_1,False)
	pipe_center_outer_4 = geompy.MakeVertexOnCurve(Arc_pipe_outer_4, 0.5, True)


	inte_outer_1 = geompy.MakeVertex(0, -Warmour_thickness/2, pipe_radius+pipe_thickness)
	inte_outer_2 = geompy.MakeVertex(pipe_radius+pipe_thickness, -Warmour_thickness/2, 0)
	inte_outer_3 = geompy.MakeVertex(0, -Warmour_thickness/2, -(pipe_radius+pipe_thickness))
	inte_outer_4 = geompy.MakeVertex(-(pipe_radius+pipe_thickness), -Warmour_thickness/2, 0)

	Arc_inte_outer_1 = geompy.MakeArcCenter(center1,inte_outer_1, inte_outer_2,False)
	inte_center_outer_1 = geompy.MakeVertexOnCurve(Arc_inte_outer_1, 0.5, True)

	Arc_inte_outer_2 = geompy.MakeArcCenter(center1,inte_outer_2, inte_outer_3,False)
	inte_center_outer_2 = geompy.MakeVertexOnCurve(Arc_inte_outer_2, 0.5, True)


	Arc_inte_outer_3 = geompy.MakeArcCenter(center1,inte_outer_3, inte_outer_4,False)
	inte_center_outer_3 = geompy.MakeVertexOnCurve(Arc_inte_outer_3, 0.5, True)

	Arc_inte_outer_4 = geompy.MakeArcCenter(center1,inte_outer_4, inte_outer_1,False)
	inte_center_outer_4 = geompy.MakeVertexOnCurve(Arc_inte_outer_4, 0.5, True)


	inte_inner_1 = geompy.MakeVertex(0, -Warmour_thickness/2, pipe_radius+pipe_thickness+copper_interlayer_thickness)
	inte_inner_2 = geompy.MakeVertex(pipe_radius+pipe_thickness+copper_interlayer_thickness, -Warmour_thickness/2, 0)
	inte_inner_3 = geompy.MakeVertex(0, -Warmour_thickness/2, -(pipe_radius+pipe_thickness+copper_interlayer_thickness))
	inte_inner_4 = geompy.MakeVertex(-(pipe_radius+pipe_thickness+copper_interlayer_thickness), -Warmour_thickness/2, 0)

	Arc_inte_inner_1 = geompy.MakeArcCenter(center1,inte_inner_1, inte_inner_2,False)
	inte_center_1 = geompy.MakeVertexOnCurve(Arc_inte_inner_1, 0.5, True)

	Arc_inte_inner_2 = geompy.MakeArcCenter(center1,inte_inner_2, inte_inner_3,False)
	inte_center_2 = geompy.MakeVertexOnCurve(Arc_inte_inner_2, 0.5, True)


	Arc_inte_inner_3 = geompy.MakeArcCenter(center1,inte_inner_3,inte_inner_4,False)
	inte_center_3 = geompy.MakeVertexOnCurve(Arc_inte_inner_3, 0.5, True)

	Arc_inte_inner_4 = geompy.MakeArcCenter(center1,inte_inner_4, inte_inner_1,False)
	inte_center_4 = geompy.MakeVertexOnCurve(Arc_inte_inner_4, 0.5, True)




	pipe_arc_1 = geompy.MakeArcCenter(center,pipe_center_1, pipe_center_2,False)
	pipe_arc_outer_1 = geompy.MakeArcCenter(center,pipe_center_outer_1, pipe_center_outer_2,False)


	pipe_arc_2 = geompy.MakeArcCenter(center,pipe_center_2, pipe_center_3,False)
	pipe_arc_outer_2 = geompy.MakeArcCenter(center,pipe_center_outer_2, pipe_center_outer_3,False)

	pipe_arc_3 = geompy.MakeArcCenter(center,pipe_center_3, pipe_center_4,False)
	pipe_arc_outer_3 = geompy.MakeArcCenter(center,pipe_center_outer_3, pipe_center_outer_4,False)


	pipe_arc_4 = geompy.MakeArcCenter(center,pipe_center_4, pipe_center_1,False)
	pipe_arc_outer_4 = geompy.MakeArcCenter(center,pipe_center_outer_4, pipe_center_outer_1,False)




	inte_arc_1 = geompy.MakeArcCenter(center1,inte_center_1, inte_center_2,False)
	inte_arc_outer_1 = geompy.MakeArcCenter(center1,inte_center_outer_1, inte_center_outer_2,False)


	inte_arc_2 = geompy.MakeArcCenter(center1,inte_center_2, inte_center_3,False)
	inte_arc_outer_2 = geompy.MakeArcCenter(center1,inte_center_outer_2, inte_center_outer_3,False)

	inte_arc_3 = geompy.MakeArcCenter(center1,inte_center_3, inte_center_4,False)
	inte_arc_outer_3 = geompy.MakeArcCenter(center1,inte_center_outer_3, inte_center_outer_4,False)


	inte_arc_4 = geompy.MakeArcCenter(center1,inte_center_4, inte_center_1,False)
	inte_arc_outer_4 = geompy.MakeArcCenter(center1,inte_center_outer_4, inte_center_outer_1,False)


	arc1 = geompy.MakeLineTwoPnt(pipe_center_1, pipe_center_outer_1)
	arc2 = geompy.MakeLineTwoPnt(pipe_center_2, pipe_center_outer_2)

	arc3 = geompy.MakeLineTwoPnt(pipe_center_3, pipe_center_outer_3)
	arc4 = geompy.MakeLineTwoPnt(pipe_center_4, pipe_center_outer_4)

	Wire_i1 = geompy.MakeWire([arc1, arc2,pipe_arc_1 , pipe_arc_outer_1], 1e-07)
	Face_i1 = geompy.MakeFaceWires([Wire_i1], 1)

	Wire_i2 = geompy.MakeWire([arc2, arc3,pipe_arc_2 , pipe_arc_outer_2], 1e-07)
	Face_i2 = geompy.MakeFaceWires([Wire_i2], 1)

	Wire_i3 = geompy.MakeWire([arc3, arc4,pipe_arc_3 , pipe_arc_outer_3], 1e-07)
	Face_i3 = geompy.MakeFaceWires([Wire_i3], 1)

	Wire_i4 = geompy.MakeWire([arc4, arc1,pipe_arc_4 , pipe_arc_outer_4], 1e-07)
	Face_i4 = geompy.MakeFaceWires([Wire_i4], 1)
	

	Extrusion_f1 = geompy.MakePrismVecH(pipe_arc_1, OY, Warmour_thickness)
	Extrusion_f2 = geompy.MakePrismVecH(pipe_arc_2, OY, Warmour_thickness)
	Extrusion_f3 = geompy.MakePrismVecH(pipe_arc_3, OY, Warmour_thickness)
	Extrusion_f4 = geompy.MakePrismVecH(pipe_arc_4, OY, Warmour_thickness)
	Extrusion_1 = geompy.MakePrismVecH(Face_i1, OY, Warmour_thickness)
	Extrusion_2 = geompy.MakePrismVecH(Face_i2, OY, Warmour_thickness)
	Extrusion_3 = geompy.MakePrismVecH(Face_i3, OY, Warmour_thickness)
	Extrusion_4 = geompy.MakePrismVecH(Face_i4, OY, Warmour_thickness)
	

	Shell_1 = geompy.MakeShell([Extrusion_f1, Extrusion_f2, Extrusion_f3, Extrusion_f4])
	Compound_1 = geompy.MakeCompound([Extrusion_1, Extrusion_2, Extrusion_3, Extrusion_4])
	Partition_1 = geompy.MakePartition([Shell_1, Compound_1], [], [], [], geompy.ShapeType["SOLID"], 0, [], 0)
	
	arc11 = geompy.MakeLineTwoPnt(inte_center_1, inte_center_outer_1)
	arc21 = geompy.MakeLineTwoPnt(inte_center_2, inte_center_outer_2)

	arc31 = geompy.MakeLineTwoPnt(inte_center_3, inte_center_outer_3)
	arc41 = geompy.MakeLineTwoPnt(inte_center_4, inte_center_outer_4)

	Wire_i11 = geompy.MakeWire([arc11, arc21,inte_arc_1 , inte_arc_outer_1], 1e-07)
	Face_i11 = geompy.MakeFaceWires([Wire_i11], 1)

	Wire_i21 = geompy.MakeWire([arc21, arc31,inte_arc_2 , inte_arc_outer_2], 1e-07)
	Face_i21 = geompy.MakeFaceWires([Wire_i21], 1)

	Wire_i31 = geompy.MakeWire([arc31, arc41,inte_arc_3 , inte_arc_outer_3], 1e-07)
	Face_i31 = geompy.MakeFaceWires([Wire_i31], 1)

	Wire_i41 = geompy.MakeWire([arc41, arc11,inte_arc_4 , inte_arc_outer_4], 1e-07)
	Face_i41 = geompy.MakeFaceWires([Wire_i41], 1)



	Extrusion_f11 = geompy.MakePrismVecH(inte_arc_1, OY, Warmour_thickness)
	Extrusion_f21 = geompy.MakePrismVecH(inte_arc_2, OY, Warmour_thickness)
	Extrusion_f31 = geompy.MakePrismVecH(inte_arc_3, OY, Warmour_thickness)
	Extrusion_f41 = geompy.MakePrismVecH(inte_arc_4, OY, Warmour_thickness)
	Extrusion_11 = geompy.MakePrismVecH(Face_i11, OY, Warmour_thickness)
	Extrusion_21 = geompy.MakePrismVecH(Face_i21, OY, Warmour_thickness)
	Extrusion_31 = geompy.MakePrismVecH(Face_i31, OY, Warmour_thickness)
	Extrusion_41 = geompy.MakePrismVecH(Face_i41, OY, Warmour_thickness)


	Shell_11 = geompy.MakeShell([Extrusion_f11, Extrusion_f21, Extrusion_f31, Extrusion_f41])
	Compound_11 = geompy.MakeCompound([Extrusion_11, Extrusion_21, Extrusion_31, Extrusion_41])
	Partition_11 = geompy.MakePartition([Shell_11, Compound_11], [], [], [], geompy.ShapeType["SOLID"], 0, [], 0)





	tun_1 = geompy.MakeVertex(width, -Warmour_thickness/2, height1)
	tun_2 = geompy.MakeVertex(-width, -Warmour_thickness/2, height1)
	tun_3 = geompy.MakeVertex(width, -Warmour_thickness/2, -(height2))
	tun_4 = geompy.MakeVertex(-(width), -Warmour_thickness/2, -height2)

	block1 = geompy.MakeLineTwoPnt(inte_center_1, tun_1)
	block2 = geompy.MakeLineTwoPnt(inte_center_2, tun_3)
	block3=geompy.MakeLineTwoPnt(tun_1, tun_3)


	Wire_block1 = geompy.MakeWire([inte_arc_1, block1,block2,block3], 1e-07)
	Face_block1 = geompy.MakeFaceWires([Wire_block1], 1)

	block11 = geompy.MakeLineTwoPnt(inte_center_3, tun_4)

	block31=geompy.MakeLineTwoPnt(tun_3, tun_4)


	block12 = geompy.MakeLineTwoPnt(inte_center_4, tun_2)

	block32=geompy.MakeLineTwoPnt(tun_2, tun_4)



	block33=geompy.MakeLineTwoPnt(tun_2, tun_1)



	Wire_block1 = geompy.MakeWire([inte_arc_1, block1,block2,block3], 1e-07)
	Face_block1 = geompy.MakeFaceWires([Wire_block1], 1)

	Wire_block2 = geompy.MakeWire([inte_arc_2, block11,block2,block31], 1e-07)
	Face_block2 = geompy.MakeFaceWires([Wire_block2], 1)

	Wire_block3 = geompy.MakeWire([inte_arc_3, block11,block12,block32], 1e-07)
	Face_block3 = geompy.MakeFaceWires([Wire_block3], 1)


	Wire_block4 = geompy.MakeWire([inte_arc_4, block33,block12,block1], 1e-07)
	Face_block4 = geompy.MakeFaceWires([Wire_block4], 1)


	Extrusion_f12 = geompy.MakePrismVecH(Face_block1, OY, Warmour_thickness)
	Extrusion_f22 = geompy.MakePrismVecH(Face_block2, OY, Warmour_thickness)
	Extrusion_f32 = geompy.MakePrismVecH(Face_block3, OY, Warmour_thickness)
	Extrusion_f42 = geompy.MakePrismVecH(Face_block4, OY, Warmour_thickness)


	Shell_12 = geompy.MakeCompound([Extrusion_f12, Extrusion_f22, Extrusion_f32, Extrusion_f42])

	Partition_12 = geompy.MakePartition([Shell_12], [], [], [], geompy.ShapeType["SOLID"], 0, [], 0)

	hand_11 = geompy.MakePrismVecH(Face_i1, OY, -pipe_protrusion)
	hand_21 = geompy.MakePrismVecH(Face_i2, OY, -pipe_protrusion)
	hand_31 = geompy.MakePrismVecH(Face_i3, OY, -pipe_protrusion)
	hand_41 = geompy.MakePrismVecH(Face_i4, OY, -pipe_protrusion)

	hand_part = geompy.MakeCompound([hand_11, hand_21,hand_31, hand_41])

	hand_mirror = geompy.MakeMirrorByPoint(hand_part, O)

	Partition_final = geompy.MakePartition([Partition_1,hand_part,hand_mirror,Partition_12,Partition_11], [], [], [], geompy.ShapeType["SOLID"], 0, [], 0)
	cu = geompy.CreateGroup(Partition_final, geompy.ShapeType["SOLID"])
	geompy.UnionIDs(cu, [316, 292, 268, 234])
	cu1 = geompy.CreateGroup(Partition_final, geompy.ShapeType["SOLID"])
	geompy.UnionIDs(cu1, [364, 330, 344, 354])
	cu2 = geompy.CreateGroup(Partition_final, geompy.ShapeType["SOLID"])
	geompy.UnionIDs(cu2, [84, 60, 36, 2])
	conv = geompy.CreateGroup(Partition_final, geompy.ShapeType["FACE"])
	geompy.UnionIDs(conv, [28, 90, 52, 76,202,229,219,185,151,161,117,134])

	cu3 = geompy.CreateGroup(Partition_final, geompy.ShapeType["SOLID"])
	geompy.UnionIDs(cu3, [156, 98, 122, 139,190,166,224,207])
	load = geompy.CreateGroup(Partition_final, geompy.ShapeType["FACE"])
	geompy.UnionIDs(load, [322])
	fixed= geompy.CreateGroup(Partition_final, geompy.ShapeType["FACE"])
	geompy.UnionIDs(fixed, [205,222,232,188,164,120,137,154])
	line = geompy.CreateGroup(Partition_final, geompy.ShapeType["EDGE"])
	geompy.UnionIDs(line, [104, 143, 126, 109, 194, 211, 177, 172,148, 131, 114, 102, 199, 182, 170, 216])

	geompy.addToStudy( O, 'O' )
	geompy.addToStudy( OX, 'OX' )
	geompy.addToStudy( OY, 'OY' )
	geompy.addToStudy( OZ, 'OZ' )
	geompy.addToStudy( Partition_final, 'Partition_final' )

	geompy.addToStudyInFather( Partition_final,cu, 'cu' )
	geompy.addToStudyInFather( Partition_final,cu1, 'cu1' )
	geompy.addToStudyInFather( Partition_final,cu2, 'cu2' )
	geompy.addToStudyInFather( Partition_final,cu3, 'cu3' )
	geompy.addToStudyInFather( Partition_final,fixed, 'fixed' )
	geompy.addToStudyInFather( Partition_final,load, 'load' )
	geompy.addToStudyInFather( Partition_final,conv, 'conv' )


	import  SMESH, SALOMEDS
	from salome.smesh import smeshBuilder

	smesh = smeshBuilder.New()

	Mesh_21 = smesh.Mesh(Partition_final)
	Regular_1D = Mesh_21.Segment()
	Number_of_Segments_1 = Regular_1D.NumberOfSegments(mesh_size)
	Quadrangle_2D = Mesh_21.Quadrangle(algo=smeshBuilder.QUADRANGLE)
	Hexa_3D = Mesh_21.Hexahedron(algo=smeshBuilder.Hexa)
	
	Regular_1D_1 = Mesh_21.Segment(geom=line)
	Number_of_Segments_2 = Regular_1D_1.NumberOfSegments(prot_mesh)
	isDone = Mesh_21.Compute()
	Sub_mesh_1 = Regular_1D_1.GetSubMesh()
	isDone = Mesh_21.Compute()
	cu = Mesh_21.GroupOnGeom(cu,'cu',SMESH.VOLUME)
	cu1 = Mesh_21.GroupOnGeom(cu1,'cu1',SMESH.VOLUME)
	cu2 = Mesh_21.GroupOnGeom(cu2,'cu2',SMESH.VOLUME)
	cu3 = Mesh_21.GroupOnGeom(cu3,'cu3',SMESH.VOLUME)
	fixed = Mesh_21.GroupOnGeom(fixed,'fixed',SMESH.FACE)
	load = Mesh_21.GroupOnGeom(load,'load',SMESH.FACE)
	conv = Mesh_21.GroupOnGeom(conv,'conv',SMESH.FACE)

	smesh.SetName(Regular_1D.GetAlgorithm(), 'Regular_1D')
	smesh.SetName(Quadrangle_2D.GetAlgorithm(), 'Quadrangle_2D')
	smesh.SetName(Hexa_3D.GetAlgorithm(), 'Hexa_3D')
	smesh.SetName(cu3, 'cu3')
	smesh.SetName(cu1, 'cu1')
	smesh.SetName(fixed, 'fixed')
	smesh.SetName(cu2, 'cu2')
	smesh.SetName(conv, 'conv')
	smesh.SetName(cu, 'cu')
	smesh.SetName(load, 'load')
	smesh.SetName(Mesh_21.GetMesh(), 'Mesh_21')
	smesh.SetName(Sub_mesh_1, 'Sub-mesh_1')
	return Mesh_21

if __name__ == '__main__':
	if len(sys.argv) == 1:
		Create(Example())
	# 1 argument provided which is the parameter file
	elif len(sys.argv) == 2:
		ParameterFile = sys.argv[1]
		sys.path.insert(0, os.path.dirname(ParameterFile))
		Parameters = __import__(os.path.splitext(os.path.basename(ParameterFile))[0])
		Create(Parameters)

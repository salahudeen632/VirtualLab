import sys
sys.dont_write_bytecode=True
import numpy as np
import os
from types import SimpleNamespace
from Scripts.Common.VLFunctions import VerifyParameters

'''
This script generates a sample using the SALOME software package which is used
to perform a Laser Flash Analysis (LFA) simulation. An optional void can be
included in the sample. An image of the sample and reference to variable names
can be found in:
https://gitlab.com/ibsim/media/-/blob/master/images/VirtualLab/LFA_Disc.png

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
	Parameters.TransRad = 0.012
	Parameters.HoleCentre = (0.00,0.00)
	Parameters.Rad_a = 0.001
	Parameters.Rad_b = 0.0005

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

	# Required variables
	ReqVar = ['Thickness','HandleWidth',
			  'HandleLength','GaugeWidth',
			  'GaugeLength','TransRad',
			  'Length1D','Length2D','Length3D']
	# Optional variables - all are needed to create a hole
	OptVar = ['HoleCentre','Rad_a','Rad_b','HoleSegmentN']

	miss = VerifyParameters(Parameters,ReqVar)
	if miss:
		error.append("The following variables are not declared in the "\
					 "mesh parameters:\n{}".format("\n".join(miss)))

	miss = VerifyParameters(Parameters,OptVar)
	if miss and len(miss)<len(OptVar):
		error.append("The following variables are not declared in the "\
					 "mesh parameters:\n{}".format("\n".join(miss)))
	if error:
		return error, warning

	# =============================================================
	# Check conditons based on the dimensions provided
	if Parameters.HandleWidth > (Parameters.GaugeWidth + 2*Parameters.TransRad):
		error.append('Handle width too wide for given gauge width and arc radius')

	if hasattr(Parameters,'Rad_a'):
		if (Parameters.Rad_a == 0 and Parameters.Rad_b !=0) or (Parameters.Rad_a != 0 and Parameters.Rad_b ==0):
			error.append('Both Parameters.Rad_a and Parameters.Rad_b must both be zero or non-zero')
		if (Parameters.Rad_a < 0 or Parameters.Rad_b < 0):
			error.append('Radii must be positive')
		if abs(Parameters.HoleCentre[1]) + 2*Parameters.Rad_b >= Parameters.GaugeWidth/2:
			error.append('Hole not entirely in testpiece')
		if abs(Parameters.HoleCentre[0]) + 2*Parameters.Rad_a >= Parameters.GaugeLength/2:
			warning.append('Hole not entirely in gauge')

	return error,warning
def Create(Parameter):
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

	


       
        part=[]
        Box_2 = geompy.MakeBoxDXDYDZ(1750, 1750, 1750)

        Translation_3 = geompy.MakeTranslation(Box_2, -875, -875, -200)
        geompy.addToStudy( Translation_3, 'Translation_3' )

        part.append(Translation_3)
        cornea = {}
        sphere={}
        f = open("/home/salahudeen/mesh_rve/outfile")

        n = 1

        for l in f:
    
            x, y, z,r = [ float(v) for v in l.split() ]
            pt = geompy.MakeVertex(x, y, z)
            cornea[n] = pt
            geompy.addToStudy(pt, "cornea_%s"%(n))
            sp=geompy.MakeSpherePntR(pt, r)
            sphere[n] = sp
            geompy.addToStudy(sp, "sphere_%s"%(n))
            part.append(sp)
            n += 1
            pass




        Partition_1 = geompy.MakePartition(part, [], [], [], geompy.ShapeType["SOLID"], 0, [], 0)
        geompy.addToStudy( Partition_1, 'Partition_1' )

        r=geompy.ExtractShapes(Partition_1, geompy.ShapeType["SOLID"], False)
        eid = geompy.GetSubShapeID(Partition_1, r[0])

        vol1= geompy.GetSubShape(Partition_1, [eid])
        geompy.addToStudyInFather(Partition_1, vol1, "vol1")


        r1=geompy.ExtractShapes(Partition_1, geompy.ShapeType["FACE"], False)
        spherep1=[]
        for i in range(0,6):
            eid1=geompy.GetSubShapeID(Partition_1, r1[i])
            Face= geompy.GetSubShape(Partition_1, [eid1])
            geompy.addToStudyInFather(Partition_1, Face, "face_%s"%(i))
            spherep1.append(eid1)
        fix1s = geompy.CreateGroup(Partition_1, geompy.ShapeType["FACE"])
        geompy.UnionIDs(fix1s, spherep1)
        geompy.addToStudyInFather( Partition_1, fix1s, 'fix1s' )

        spherep=[]
        for i in range(1,n):
            eid1=geompy.GetSubShapeID(Partition_1, r[i])
            Face= geompy.GetSubShape(Partition_1, [eid1])
            geompy.addToStudyInFather(Partition_1, Face, "sphere_%s"%(i))
            spherep.append(eid1)
        rhe = geompy.CreateGroup(Partition_1, geompy.ShapeType["SOLID"])
        geompy.UnionIDs(rhe, spherep)
        geompy.addToStudyInFather( Partition_1, rhe, 'rhe' )


        import  SMESH, SALOMEDS
        from salome.smesh import smeshBuilder

        smesh = smeshBuilder.New()
#smesh.SetEnablePublish( False ) # Set to False to avoid publish in study if not needed or in some particular situations:
                                 # multiples meshes built in parallel, complex and numerous mesh edition (performance)

        Mesh_1 = smesh.Mesh(Partition_1)
        NETGEN_2D3D_1 = smesh.CreateHypothesis('NETGEN_2D3D', 'libNETGENEngine.so')
        NETGEN_3D_Parameters_1 = smesh.CreateHypothesis('NETGEN_Parameters', 'NETGENEngine')
        NETGEN_3D_Parameters_1.SetMaxSize( 297.913 )
        NETGEN_3D_Parameters_1.SetMinSize( 0.195275 )
        NETGEN_3D_Parameters_1.SetSecondOrder( 0 )
        NETGEN_3D_Parameters_1.SetOptimize( 1 )
        NETGEN_3D_Parameters_1.SetFineness( 4 )
        NETGEN_3D_Parameters_1.SetChordalError( -1 )
        NETGEN_3D_Parameters_1.SetChordalErrorEnabled( 0 )
        NETGEN_3D_Parameters_1.SetUseSurfaceCurvature( 1 )
        NETGEN_3D_Parameters_1.SetFuseEdges( 1 )
        NETGEN_3D_Parameters_1.SetQuadAllowed( 0 )
        NETGEN_3D_Parameters_1.SetCheckChartBoundary( 208 )

        status = Mesh_1.AddHypothesis(NETGEN_3D_Parameters_1)
        status = Mesh_1.AddHypothesis(NETGEN_2D3D_1)
        fix1s = Mesh_1.GroupOnGeom(fix1s,'fix1s',SMESH.FACE)
        vol1 = Mesh_1.GroupOnGeom(vol1,'vol1',SMESH.VOLUME)
        rhe = Mesh_1.GroupOnGeom(rhe,'rhe',SMESH.VOLUME)
        isDone = Mesh_1.Compute()
        Mesh_1.Scale( Mesh_1, SMESH.PointStruct ( 0, 0, 0 ), [ 2.789, 2.789, 2.789 ], 0 )
        Mesh_1.Scale( Mesh_1, SMESH.PointStruct ( 0, 0, 0 ), [ 0.0001, 0.0001, 0.0001 ], 0 )
        Mesh_1.Scale( Mesh_1, SMESH.PointStruct ( 0, 0, 0 ), [ 0.001, 0.001, 0.001 ], 0 )
        try:
          Mesh_1.ExportMED(r'/home/salahudeen/mesh_rve/Mesh_1.med',auto_groups=0,minor=40,overwrite=1,meshPart=None,autoDimension=1)
       
        except:
          print('ExportMED() failed. Invalid file name?')

        

        globals().update(locals())

        return Mesh_1
        

if __name__ == '__main__':
	if len(sys.argv) == 1:
		Create(Example())
	# 1 argument provided which is the parameter file
	elif len(sys.argv) == 2:
		ParameterFile = sys.argv[1]
		sys.path.insert(0, os.path.dirname(ParameterFile))
		Parameters = __import__(os.path.splitext(os.path.basename(ParameterFile))[0])
		Create(Parameters)

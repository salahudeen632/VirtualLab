#!/usr/bin/env python

###
### This file is generated automatically by SALOME v9.3.0 with dump python functionality
###

import sys
import salome

salome.salome_init()
import salome_notebook
notebook = salome_notebook.NoteBook()
sys.path.insert(0, r'/home/alex/VirtualLab/Scripts/Experiments/Tensile/Sandbox')

###
### GEOM component
###

import GEOM
from salome.geom import geomBuilder
import math
import SALOMEDS


geompy = geomBuilder.New()

O = geompy.MakeVertex(0, 0, 0)
OX = geompy.MakeVectorDXDYDZ(1, 0, 0)
OY = geompy.MakeVectorDXDYDZ(0, 1, 0)
OZ = geompy.MakeVectorDXDYDZ(0, 0, 1)
Vertex_1 = geompy.MakeVertex(100, 100, 100)
Sphere_1 = geompy.MakeSpherePntR(Vertex_1, 20)
Box_1 = geompy.MakeBoxDXDYDZ(200, 200, 200)
Scale_1 = geompy.MakeScaleAlongAxes(Sphere_1, Vertex_1, 4, 1, 1)
Cut_1 = geompy.MakeCutList(Box_1, [Scale_1], True)
geompy.addToStudy( O, 'O' )
geompy.addToStudy( OX, 'OX' )
geompy.addToStudy( OY, 'OY' )
geompy.addToStudy( OZ, 'OZ' )
geompy.addToStudy( Vertex_1, 'Vertex_1' )
geompy.addToStudy( Sphere_1, 'Sphere_1' )
geompy.addToStudy( Box_1, 'Box_1' )
geompy.addToStudy( Scale_1, 'Scale_1' )
geompy.addToStudy( Cut_1, 'Cut_1' )

###
### SMESH component
###

import  SMESH, SALOMEDS
from salome.smesh import smeshBuilder

smesh = smeshBuilder.New()
#smesh.SetEnablePublish( False ) # Set to False to avoid publish in study if not needed or in some particular situations:
                                 # multiples meshes built in parallel, complex and numerous mesh edition (performance)

Mesh_1 = smesh.Mesh(Scale_1)
NETGEN_1D_2D_3D = Mesh_1.Tetrahedron(algo=smeshBuilder.NETGEN_1D2D3D)
NETGEN_3D_Parameters_1 = NETGEN_1D_2D_3D.Parameters()
NETGEN_3D_Parameters_1.SetMaxSize( 16.9706 )
NETGEN_3D_Parameters_1.SetMinSize( 0.203168 )
NETGEN_3D_Parameters_1.SetSecondOrder( 0 )
NETGEN_3D_Parameters_1.SetOptimize( 1 )
NETGEN_3D_Parameters_1.SetFineness( 4 )
NETGEN_3D_Parameters_1.SetChordalError( -1 )
NETGEN_3D_Parameters_1.SetChordalErrorEnabled( 0 )
NETGEN_3D_Parameters_1.SetUseSurfaceCurvature( 1 )
NETGEN_3D_Parameters_1.SetFuseEdges( 1 )
NETGEN_3D_Parameters_1.SetQuadAllowed( 0 )
NETGEN_3D_Parameters_1.SetCheckChartBoundary( 224 )
isDone = Mesh_1.Compute()
Mesh_2 = smesh.Mesh(Scale_1)
NETGEN_1D_2D = Mesh_2.Triangle(algo=smeshBuilder.NETGEN_1D2D)
NETGEN_2D_Parameters_1 = NETGEN_1D_2D.Parameters()
NETGEN_2D_Parameters_1.SetMaxSize( 16.9706 )
NETGEN_2D_Parameters_1.SetMinSize( 0.203168 )
NETGEN_2D_Parameters_1.SetSecondOrder( 1 )
NETGEN_2D_Parameters_1.SetOptimize( 1 )
NETGEN_2D_Parameters_1.SetFineness( 4 )
NETGEN_2D_Parameters_1.SetChordalError( -1 )
NETGEN_2D_Parameters_1.SetChordalErrorEnabled( 0 )
NETGEN_2D_Parameters_1.SetUseSurfaceCurvature( 1 )
NETGEN_2D_Parameters_1.SetFuseEdges( 1 )
NETGEN_2D_Parameters_1.SetWorstElemMeasure( 21911 )
NETGEN_2D_Parameters_1.SetUseDelauney( 0 )
NETGEN_2D_Parameters_1.SetQuadAllowed( 0 )
NETGEN_2D_Parameters_1.SetCheckChartBoundary( 224 )
isDone = Mesh_2.Compute()
Mesh_3 = smesh.Mesh(Scale_1)
status = Mesh_3.AddHypothesis(NETGEN_2D_Parameters_1)
NETGEN_1D_2D_1 = Mesh_3.Triangle(algo=smeshBuilder.NETGEN_1D2D)
isDone = Mesh_3.Compute()
NETGEN_3D_Parameters_2 = smesh.CreateHypothesis('NETGEN_Parameters', 'NETGENEngine')
NETGEN_3D_Parameters_2.SetMaxSize( 16.9706 )
NETGEN_3D_Parameters_2.SetMinSize( 0.203168 )
NETGEN_3D_Parameters_2.SetSecondOrder( 1 )
NETGEN_3D_Parameters_2.SetOptimize( 1 )
NETGEN_3D_Parameters_2.SetFineness( 5 )
NETGEN_3D_Parameters_2.SetGrowthRate( 0.1 )
NETGEN_3D_Parameters_2.SetNbSegPerEdge( 3 )
NETGEN_3D_Parameters_2.SetNbSegPerRadius( 5 )
NETGEN_3D_Parameters_2.SetChordalError( -1 )
NETGEN_3D_Parameters_2.SetChordalErrorEnabled( 1 )
NETGEN_3D_Parameters_2.SetUseSurfaceCurvature( 1 )
NETGEN_3D_Parameters_2.SetFuseEdges( 1 )
NETGEN_3D_Parameters_2.SetUseDelauney( 0 )
NETGEN_3D_Parameters_2.SetCheckChartBoundary( 0 )
NETGEN_3D_Parameters_2.SetQuadAllowed( 0 )
Mesh_4 = smesh.Mesh(Cut_1)
NETGEN_1D_2D_3D_1 = Mesh_4.Tetrahedron(algo=smeshBuilder.NETGEN_1D2D3D)
NETGEN_3D_Parameters_3 = NETGEN_1D_2D_3D_1.Parameters()
NETGEN_3D_Parameters_3.SetMaxSize( 34.641 )
NETGEN_3D_Parameters_3.SetMinSize( 0.0047203 )
NETGEN_3D_Parameters_3.SetSecondOrder( 1 )
NETGEN_3D_Parameters_3.SetOptimize( 1 )
NETGEN_3D_Parameters_3.SetFineness( 5 )
NETGEN_3D_Parameters_3.SetGrowthRate( 0.1 )
NETGEN_3D_Parameters_3.SetNbSegPerEdge( 3 )
NETGEN_3D_Parameters_3.SetNbSegPerRadius( 5 )
NETGEN_3D_Parameters_3.SetChordalError( -1 )
NETGEN_3D_Parameters_3.SetChordalErrorEnabled( 0 )
NETGEN_3D_Parameters_3.SetUseSurfaceCurvature( 1 )
NETGEN_3D_Parameters_3.SetFuseEdges( 1 )
NETGEN_3D_Parameters_3.SetCheckChartBoundary( 0 )
NETGEN_3D_Parameters_3.SetQuadAllowed( 0 )
isDone = Mesh_4.Compute()


## Set names of Mesh objects
smesh.SetName(NETGEN_1D_2D.GetAlgorithm(), 'NETGEN 1D-2D')
smesh.SetName(NETGEN_1D_2D_3D.GetAlgorithm(), 'NETGEN 1D-2D-3D')
smesh.SetName(Mesh_1.GetMesh(), 'Mesh_1')
smesh.SetName(NETGEN_2D_Parameters_1, 'NETGEN 2D Parameters_1')
smesh.SetName(NETGEN_3D_Parameters_1, 'NETGEN 3D Parameters_1')
smesh.SetName(NETGEN_3D_Parameters_3, 'NETGEN 3D Parameters_3')
smesh.SetName(NETGEN_3D_Parameters_2, 'NETGEN 3D Parameters_2')
smesh.SetName(Mesh_2.GetMesh(), 'Mesh_2')
smesh.SetName(Mesh_3.GetMesh(), 'Mesh_3')
smesh.SetName(Mesh_4.GetMesh(), 'Mesh_4')


if salome.sg.hasDesktop():
  salome.sg.updateObjBrowser()

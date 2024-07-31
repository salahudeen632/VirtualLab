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
Box_1 = geompy.MakeBoxDXDYDZ(200, 200, 200)
Sphere_1 = geompy.MakeSpherePntR(Vertex_1, 20)
Scale_1 = geompy.MakeScaleAlongAxes(Sphere_1, Vertex_1, 4.5, 1, 1)
geomObj_1 = geompy.MakeGlueEdges(Scale_1, 1e-07)
geomObj_2 = geompy.MakeGlueFaces(Scale_1, 1e-07)
geomObj_3 = geompy.MakeGlueEdges(Scale_1, 1e-07)
Limit_tolerance_1 = geompy.LimitTolerance(Scale_1, 2e-06)
geompy.addToStudy( O, 'O' )
geompy.addToStudy( OX, 'OX' )
geompy.addToStudy( OY, 'OY' )
geompy.addToStudy( OZ, 'OZ' )
geompy.addToStudy( Vertex_1, 'Vertex_1' )
geompy.addToStudy( Sphere_1, 'Sphere_1' )
geompy.addToStudy( Box_1, 'Box_1' )
geompy.addToStudy( Scale_1, 'Scale_1' )
geompy.addToStudy( Limit_tolerance_1, 'Limit_tolerance_1' )

###
### SMESH component
###

import  SMESH, SALOMEDS
from salome.smesh import smeshBuilder

smesh = smeshBuilder.New()
#smesh.SetEnablePublish( False ) # Set to False to avoid publish in study if not needed or in some particular situations:
                                 # multiples meshes built in parallel, complex and numerous mesh edition (performance)

NETGEN_3D_Parameters_1 = smesh.CreateHypothesis('NETGEN_Parameters', 'NETGENEngine')
NETGEN_3D_Parameters_1.SetMaxSize( 24.4949 )
NETGEN_3D_Parameters_1.SetMinSize( 0.036989 )
NETGEN_3D_Parameters_1.SetSecondOrder( 1 )
NETGEN_3D_Parameters_1.SetOptimize( 1 )
NETGEN_3D_Parameters_1.SetFineness( 2 )
NETGEN_3D_Parameters_1.SetChordalError( -1 )
NETGEN_3D_Parameters_1.SetChordalErrorEnabled( 1 )
NETGEN_3D_Parameters_1.SetUseSurfaceCurvature( 1 )
NETGEN_3D_Parameters_1.SetFuseEdges( 1 )
NETGEN_3D_Parameters_1.SetCheckChartBoundary( 0 )
NETGEN_3D_Parameters_1.SetQuadAllowed( 1 )
NETGEN_3D_Parameters_1.UnsetLocalSizeOnEntry("smeshObj_1")
NETGEN_1D_2D_3D = smesh.CreateHypothesis('NETGEN_2D3D', 'NETGENEngine')
NETGEN_3D_Parameters_2 = smesh.CreateHypothesis('NETGEN_Parameters', 'NETGENEngine')
NETGEN_3D_Parameters_2.SetMaxSize( 24.4949 )
NETGEN_3D_Parameters_2.SetMinSize( 0.036989 )
NETGEN_3D_Parameters_2.SetSecondOrder( 0 )
NETGEN_3D_Parameters_2.SetOptimize( 1 )
NETGEN_3D_Parameters_2.SetFineness( 2 )
NETGEN_3D_Parameters_2.SetChordalError( -1 )
NETGEN_3D_Parameters_2.SetChordalErrorEnabled( 1 )
NETGEN_3D_Parameters_2.SetUseSurfaceCurvature( 1 )
NETGEN_3D_Parameters_2.SetFuseEdges( 1 )
NETGEN_3D_Parameters_2.SetCheckChartBoundary( 0 )
NETGEN_3D_Parameters_2.SetQuadAllowed( 1 )
NETGEN_3D_Parameters_3 = smesh.CreateHypothesis('NETGEN_Parameters', 'NETGENEngine')
NETGEN_3D_Parameters_3.SetMaxSize( 24.4949 )
NETGEN_3D_Parameters_3.SetMinSize( 0.036989 )
NETGEN_3D_Parameters_3.SetSecondOrder( 1 )
NETGEN_3D_Parameters_3.SetOptimize( 1 )
NETGEN_3D_Parameters_3.SetFineness( 2 )
NETGEN_3D_Parameters_3.SetChordalError( -1 )
NETGEN_3D_Parameters_3.SetChordalErrorEnabled( 1 )
NETGEN_3D_Parameters_3.SetUseSurfaceCurvature( 1 )
NETGEN_3D_Parameters_3.SetFuseEdges( 1 )
NETGEN_3D_Parameters_3.SetQuadAllowed( 0 )
NETGEN_3D_Parameters_3.SetCheckChartBoundary( 156 )

## some objects were removed
aStudyBuilder = salome.myStudy.NewBuilder()
SO = salome.myStudy.FindObjectIOR(salome.myStudy.ConvertObjectToIOR(smeshObj_1))
if SO: aStudyBuilder.RemoveObjectWithChildren(SO)

## Set names of Mesh objects
smesh.SetName(NETGEN_1D_2D_3D, 'NETGEN 1D-2D-3D')
smesh.SetName(NETGEN_3D_Parameters_3, 'NETGEN 3D Parameters_3')
smesh.SetName(NETGEN_3D_Parameters_2, 'NETGEN 3D Parameters_2')
smesh.SetName(NETGEN_3D_Parameters_1, 'NETGEN 3D Parameters_1')

###
### PARAVIS component
###

import pvsimple
pvsimple.ShowParaviewView()
# trace generated using paraview version 5.6.0-RC1

#### import the simple module from the paraview
from pvsimple import *
#### disable automatic camera reset on 'Show'
pvsimple._DisableFirstRenderCameraReset()

# create a new 'MED Reader'
a1D_0001_2D_0001_3D_0001med = MEDReader(FileName='/home/alex/VirtualLab/Output/Tensile/ML_Study/Meshes/Void/XYZ_Scale_4_1_1/xyz_0.0_0.0_0.0/1D_0.001_2D_0.001_3D_0.001.med')

# get active view
renderView1 = GetActiveViewOrCreate('RenderView')
# uncomment following to set a specific view size
# renderView1.ViewSize = [2246, 1082]

# show data in view
a1D_0001_2D_0001_3D_0001medDisplay = Show(a1D_0001_2D_0001_3D_0001med, renderView1)

# trace defaults for the display properties.
a1D_0001_2D_0001_3D_0001medDisplay.Representation = 'Surface'

# reset view to fit data
renderView1.ResetCamera()

# update the view to ensure updated data information
renderView1.Update()

# destroy a1D_0001_2D_0001_3D_0001med
Delete(a1D_0001_2D_0001_3D_0001med)
del a1D_0001_2D_0001_3D_0001med

# create a new 'MED Reader'
a1D_0001_2D_0001_3D_0001med = MEDReader(FileName='/home/alex/VirtualLab/Output/Tensile/ML_Study/Meshes/Void/XYZ_Scale_4_1_1/xyz_0.0_0.0_0.0/1D_0.001_2D_0.001_3D_0.001.med')

# show data in view
a1D_0001_2D_0001_3D_0001medDisplay = Show(a1D_0001_2D_0001_3D_0001med, renderView1)

# trace defaults for the display properties.
a1D_0001_2D_0001_3D_0001medDisplay.Representation = 'Surface'

# reset view to fit data
renderView1.ResetCamera()

# update the view to ensure updated data information
renderView1.Update()

# destroy a1D_0001_2D_0001_3D_0001med
Delete(a1D_0001_2D_0001_3D_0001med)
del a1D_0001_2D_0001_3D_0001med

# create a new 'MED Reader'
a1D_0001_2D_0001_3D_0001med = MEDReader(FileName='/home/alex/VirtualLab/Output/Tensile/ML_Study/Meshes/Void/XYZ_Scale_4_1_1/xyz_0.0_0.0_0.0/1D_0.001_2D_0.001_3D_0.001.med')

# show data in view
a1D_0001_2D_0001_3D_0001medDisplay = Show(a1D_0001_2D_0001_3D_0001med, renderView1)

# trace defaults for the display properties.
a1D_0001_2D_0001_3D_0001medDisplay.Representation = 'Surface'

# reset view to fit data
renderView1.ResetCamera()

# update the view to ensure updated data information
renderView1.Update()

# destroy a1D_0001_2D_0001_3D_0001med
Delete(a1D_0001_2D_0001_3D_0001med)
del a1D_0001_2D_0001_3D_0001med

# create a new 'MED Reader'
a1D_0001_2D_0001_3D_0001med = MEDReader(FileName='/home/alex/VirtualLab/Output/Tensile/ML_Study/Meshes/Void/XYZ_Scale_4_1_1/xyz_0.0_0.0_0.0/1D_0.001_2D_0.001_3D_0.001.med')

# show data in view
a1D_0001_2D_0001_3D_0001medDisplay = Show(a1D_0001_2D_0001_3D_0001med, renderView1)

# trace defaults for the display properties.
a1D_0001_2D_0001_3D_0001medDisplay.Representation = 'Surface'

# reset view to fit data
renderView1.ResetCamera()

# update the view to ensure updated data information
renderView1.Update()

#### saving camera placements for all active views

# current camera placement for renderView1
renderView1.CameraPosition = [0.05514372011840706, 0.01211684316716446, 0.0005046413936713023]
renderView1.CameraFocalPoint = [0.05439230484541326, 0.01199999999999999, 0.0014999999999999896]
renderView1.CameraViewUp = [-0.02713214136287764, -0.9902374645683705, -0.1367245796127024]
renderView1.CameraParallelScale = 0.055720488389786806


if salome.sg.hasDesktop():
  salome.sg.updateObjBrowser()

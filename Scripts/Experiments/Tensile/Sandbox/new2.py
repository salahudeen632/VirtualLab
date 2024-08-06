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
geomObj_4 = geompy.LimitTolerance(Scale_1, 2e-06)
geompy.addToStudy( O, 'O' )
geompy.addToStudy( OX, 'OX' )
geompy.addToStudy( OY, 'OY' )
geompy.addToStudy( OZ, 'OZ' )
geompy.addToStudy( Vertex_1, 'Vertex_1' )
geompy.addToStudy( Sphere_1, 'Sphere_1' )
geompy.addToStudy( Box_1, 'Box_1' )
geompy.addToStudy( Scale_1, 'Scale_1' )

###
### SMESH component
###

import  SMESH, SALOMEDS
from salome.smesh import smeshBuilder

smesh = smeshBuilder.New()
#smesh.SetEnablePublish( False ) # Set to False to avoid publish in study if not needed or in some particular situations:
                                 # multiples meshes built in parallel, complex and numerous mesh edition (performance)

Max_Element_Volume_1 = smesh.CreateHypothesis('MaxElementVolume')
Max_Element_Volume_1.SetMaxElementVolume( 6716.99 )
Mesh_1 = smesh.Mesh(Scale_1)
Regular_1D = Mesh_1.Segment()
Max_Size_1 = Regular_1D.MaxSize(18.868)
MEFISTO_2D = Mesh_1.Triangle(algo=smeshBuilder.MEFISTO)
NETGEN_3D = Mesh_1.Tetrahedron()
isDone = Mesh_1.Compute()


## Set names of Mesh objects
smesh.SetName(Regular_1D.GetAlgorithm(), 'Regular_1D')
smesh.SetName(NETGEN_3D.GetAlgorithm(), 'NETGEN 3D')
smesh.SetName(MEFISTO_2D.GetAlgorithm(), 'MEFISTO_2D')
smesh.SetName(Max_Size_1, 'Max Size_1')
smesh.SetName(Mesh_1.GetMesh(), 'Mesh_1')
smesh.SetName(Max_Element_Volume_1, 'Max. Element Volume_1')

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
renderView1.InteractionMode = 'Selection'
renderView1.CameraPosition = [0.05514372011840706, 0.01211684316716446, 0.0005046413936713023]
renderView1.CameraFocalPoint = [0.05439230484541326, 0.01199999999999999, 0.0014999999999999896]
renderView1.CameraViewUp = [-0.02713214136287764, -0.9902374645683705, -0.1367245796127024]
renderView1.CameraParallelScale = 0.055720488389786806


if salome.sg.hasDesktop():
  salome.sg.updateObjBrowser()

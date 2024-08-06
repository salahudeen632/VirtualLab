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
Ellipse_1 = geompy.MakeEllipse(None, None, 200, 100)
Ellipse_2 = geompy.MakeEllipse(None, None, 200, 100)
Ellipse_3 = geompy.MakeEllipse(None, None, 200, 100)
Revolution_1 = geompy.MakeRevolution(Ellipse_3, OY, 180*math.pi/180.0)
geompy.addToStudy( O, 'O' )
geompy.addToStudy( OX, 'OX' )
geompy.addToStudy( OY, 'OY' )
geompy.addToStudy( OZ, 'OZ' )
geompy.addToStudy( Ellipse_1, 'Ellipse_1' )
geompy.addToStudy( Ellipse_2, 'Ellipse_2' )
geompy.addToStudy( Ellipse_3, 'Ellipse_3' )
geompy.addToStudy( Revolution_1, 'Revolution_1' )


if salome.sg.hasDesktop():
  salome.sg.updateObjBrowser()

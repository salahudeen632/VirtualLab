# -*- coding: utf-8 -*-

###
### This file is generated automatically by SALOME v7.6.0 with dump python functionality
###

import sys
import salome

salome.salome_init()
import salome_notebook
notebook = salome_notebook.NoteBook()
sys.path.insert(0, r'/home/salahudeen')

###
### GEOM component
###

import GEOM
from salome.geom import geomBuilder
import math
import SALOMEDS



geompy = geomBuilder.New()
part=[]
Box_2 = geompy.MakeBoxDXDYDZ(5750, 5750, 5750)

Translation_3 = geompy.MakeTranslation(Box_2, -2500, -2500, 0)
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




if salome.sg.hasDesktop():
  salome.sg.updateObjBrowser()

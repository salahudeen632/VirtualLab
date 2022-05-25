import sys
sys.dont_write_bytecode=True
import h5py
import numpy as np
import os
from VLFunctions import MeshInfo, MaterialProperty

import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.gridspec as gridspec
#visualization and paraview functions

import SalomeFunc
#from pvsimple import *

import scipy.ndimage
from importlib import import_module
from scipy.interpolate import RegularGridInterpolator

pvsimple._DisableFirstRenderCameraReset()

def Single(Info, SimDict):
    Parameters = SimDict["Parameters"]
    print(Parameters)

    ResFile = '{}/TensileTest.rmed'.format(SimDict['ASTER'])
#============================================================================
    # open result file using h5py
    g = h5py.File(ResFile, 'r')

    # might be reformulated here
    gRes_a = g['/CHA/Disp_Displacement']
    gRes_b = g['/CHA/Disp_Strain']
    gRes_c = g['/CHA/Disp_Stress']

    steps = gRes_a.keys() # temp values only in last step
    time = [gRes_a[step].attrs['PDT'] for step in steps]


#============================================================================
    # Get mesh information from the results file

    # If mesh info file exists import it
    if os.path.isfile("{}/{}.py".format(Info.MESH_DIR,Parameters.Mesh)):
        sys.path.insert(0,Info.MESH_DIR)
        VLMesh = import_module(Parameters.Mesh)
        pointCoordLeft = []
        pointCoordRight = []
        for i in range (len(Parameters.distance)):
            pointCoordLeft.append([VLMesh.HandleLength + VLMesh.TransRad + VLMesh.GaugeLength*0.5 - Parameters.distance[i], VLMesh.HandleWidth*0.5 , VLMesh.Thickness])
            pointCoordRight.append([VLMesh.HandleLength + VLMesh.TransRad + VLMesh.GaugeLength*0.5 + Parameters.distance[i], VLMesh.HandleWidth*0.5 , VLMesh.Thickness])

        print('Coordinates of points to be tracked (from left to right): ')

        for i in range (len(Parameters.distance)):
            tempstring = ('point id %f' %(i+1))  + ('[ %s, %s, %s]' %(pointCoordLeft[i][0], pointCoordLeft[i][1], pointCoordLeft[i][2])) + ' and '+ ('[ %s, %s, %s]' %(pointCoordRight[i][0], pointCoordRight[i][1], pointCoordRight[i][2]))
            print(tempstring)


        pvsimple.ShowParaviewView()
        pvsimple._DisableFirstRenderCameraReset()
        tensileTestrmed = MEDReader(FileName= ResFile)
        SetActiveSource(tensileTestrmed)
        renderView1 = GetActiveViewOrCreate('RenderView')
        tensileTestrmedDisplay = Show(tensileTestrmed, renderView1)
        tensileTestrmedDisplay.Representation = 'Surface'
        tensileTestrmedDisplay = Show(tensileTestrmed, renderView1)
        renderView1.ResetCamera()
        renderView1.Update()

        for i in range (len (Parameters.scalarDistribution)):
            if Parameters.Force != 0.0:
                ColorBy(tensileTestrmedDisplay, ('POINTS', 'Disp_Displacement', 'Magnitude'))
                tensileTestrmedDisplay.RescaleTransferFunctionToDataRange(True, False)
                tensileTestrmedDisplay.SetScalarBarVisibility(renderView1, True)
                disp_DisplacementLUT = GetColorTransferFunction('Disp_Displacement')
                disp_DisplacementPWF = GetOpacityTransferFunction('Disp_Displacement')

            if Parameters.Displacement != 0.0:
                ColorBy(tensileTestrmedDisplay, ('POINTS', 'Force_Displacement', 'Magnitude'))
                tensileTestrmedDisplay.RescaleTransferFunctionToDataRange(True, False)
                tensileTestrmedDisplay.SetScalarBarVisibility(renderView1, True)
                disp_DisplacementLUT = GetColorTransferFunction('Disp_Displacement')
                disp_DisplacementPWF = GetOpacityTransferFunction('Disp_Displacement')
        # save images!!!!


        if len(Parameters.plot) != 0:
            plotOverLine1 = PlotOverLine(Input=tensileTestrmed,
            Source='High Resolution Line Source')
            for j in range (len (Parameters.distance)):
                for i in range (len (Parameters.plot)):
                    plotOverLine1.Source.Point1 = [pointCoordLeft[j][0], pointCoordLeft[j][1], pointCoordLeft[i][2]]
                    plotOverLine1.Source.Point2 = [pointCoordRight[j][0], pointCoordRight[j][1], pointCoordRight[j][2]]

        else:
            print('No plot required..')




    else :
        print('mesh file is not found!!')#pass

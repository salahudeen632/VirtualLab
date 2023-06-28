import pvsimple
pvsimple.ShowParaviewView()
# trace generated using paraview version 5.6.0-RC1

#### import the simple module from the paraview
from pvsimple import *
#### disable automatic camera reset on 'Show'
pvsimple._DisableFirstRenderCameraReset()

# find source
transform1 = FindSource('Transform1')

# create a new 'Clip'
clip1 = Clip(Input=transform1)

# Properties modified on clip1.ClipType
clip1.ClipType.Origin = [-0.0125, 8.673617379884035e-19, 1.0842021724855044e-19]

# Properties modified on clip1.ClipType
clip1.ClipType.Origin = [-0.0125, 8.673617379884035e-19, 1.0842021724855044e-19]

# get active view
renderView1 = GetActiveViewOrCreate('RenderView')
# uncomment following to set a specific view size
# renderView1.ViewSize = [1306, 796]

# show data in view
clip1Display = Show(clip1, renderView1)

# trace defaults for the display properties.
clip1Display.Representation = 'Surface'

# hide data in view
Hide(transform1, renderView1)

# update the view to ensure updated data information
renderView1.Update()

# Properties modified on clip1
clip1.Invert = 0

# update the view to ensure updated data information
renderView1.Update()

# create a new 'Clip'
clip2 = Clip(Input=clip1)

# Properties modified on clip2.ClipType
clip2.ClipType.Origin = [0.0125, 1.450884342550033e-05, -7.399272918699989e-05]

# Properties modified on clip2.ClipType
clip2.ClipType.Origin = [0.0125, 1.450884342550033e-05, -7.399272918699989e-05]

# show data in view
clip2Display = Show(clip2, renderView1)

# trace defaults for the display properties.
clip2Display.Representation = 'Surface'

# hide data in view
Hide(clip1, renderView1)

# update the view to ensure updated data information
renderView1.Update()

# create a new 'Integrate Variables'
integrateVariables1 = IntegrateVariables(Input=clip2)

# Create a new 'SpreadSheet View'
spreadSheetView1 = CreateView('SpreadSheetView')
spreadSheetView1.ColumnToSort = ''
spreadSheetView1.BlockSize = 1024
# uncomment following to set a specific view size
# spreadSheetView1.ViewSize = [400, 400]

# get layout
layout1 = GetLayout()

# place view in the layout
layout1.AssignView(2, spreadSheetView1)

# show data in view
integrateVariables1Display = Show(integrateVariables1, spreadSheetView1)

# update the view to ensure updated data information
renderView1.Update()

# update the view to ensure updated data information
spreadSheetView1.Update()

# Properties modified on spreadSheetView1
spreadSheetView1.FieldAssociation = 'Cell Data'

# export view
ExportView('/home/ibsim/VirtualLab/Output/Tensile/WIP_TensileBenchmark/Meshes/TiBA02/IBSim/-50/CSA.csv', view=spreadSheetView1)

#### saving camera placements for all active views

# current camera placement for renderView1
renderView1.CameraPosition = [0.03066000020503375, 0.0, 0.4200748618043622]
renderView1.CameraFocalPoint = [0.03066000020503375, 0.0, 0.0]
renderView1.CameraParallelScale = 0.10872337460377839


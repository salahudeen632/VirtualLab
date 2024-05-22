import salome
import GEOM
from salome.geom import geomBuilder
import SALOMEDS
import math

# Start the Salome session
salome.salome_init()
theStudy = salome.myStudy

# Initialize the geometry module
geompy = geomBuilder.New()

# Define the radii for the spheroid
radx = 10  # Radius along the x-axis
rady = 5   # Radius along the y-axis
radz = 7   # Radius along the z-axis

# Create an ellipse in the YZ plane with center at the origin
ellipse_center = geompy.MakeVertex(0, 0, 0)
ellipse = geompy.MakeEllipse(ellipse_center, O, radz, rady)

ellipsoid = geompy.MakeRevolution(ellipse, revolution_axis, 180)


# Add the ellipse, ellipsoid shell, ellipsoid face, and ellipsoid prism to the study
geompy.addToStudy(ellipse, "Ellipse")
geompy.addToStudy(ellipsoid, "Ellipsoid Shell")

# Visualize the objects in the Salome GUI
if salome.sg.hasDesktop():
    salome.sg.updateObjBrowser()


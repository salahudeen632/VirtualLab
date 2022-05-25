import shutil
import os
import sys
sys.dont_write_bytecode=True
import numpy as np
import h5py
import matplotlib.pyplot as plt
import time
from bisect import bisect_left as bl
import shutil

from Scripts.Common.VLFunctions import MeshInfo,ASCIIname
from Scripts.Common.VLPackages import SalomeRun, ERMESRun
from DA.Functions import Uniformity3 as UniformityScore


def HYC(VL, SimDict):


    Parameters = SimDict['Parameters']
    

   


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
from subprocess import Popen
  
def microstructure(VL,DDDict):
   
    cmd = "{}/./microstructureGenerator".format(DDDict['PREdd1'])
      
    process = Popen([cmd],stdout=sys.stdout, stderr=sys.stderr,shell='TRUE')
    process.wait()


       

    

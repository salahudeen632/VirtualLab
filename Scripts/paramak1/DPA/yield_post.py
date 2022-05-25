from types import SimpleNamespace as Namespace
import numpy as N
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
 
def microstructure(VL,DPADict):
	dpa=[0]
	dpalen=len(dpa)
	path6=os.path.join('{}'+'/'+ 'dpatot')
	f2=open(path6.format(DPADict['CALC_DIR']),"w")
	f2.close()
	for i in range(0,dpalen):
	    path1 = os.path.join('{}'+'/'+'dpatu'+ str(int(i)))
	    f=open(path1.format(DPADict['CALC_DIR']),"r")
	    lines=f.readlines()
	    for line in lines:
	        f3=open(path6.format(DPADict['CALC_DIR']),"a")
	        f3.write(str(float(line))+"\n")
	        f3.close()
        

	path6=os.path.join('{}'+'/'+ 'dpatotcu')
	f2=open(path6.format(DPADict['CALC_DIR']),"w")
	f2.close()
	for i in range(0,dpalen):
	    path1 = os.path.join('{}'+'/'+'dpacu'+ str(int(i)))
	    f=open(path1.format(DPADict['CALC_DIR']),"r")
	    lines=f.readlines()
	    for line in lines:
	        f3=open(path6.format(DPADict['CALC_DIR']),"a")
	        f3.write(str(float(line))+"\n")
	        f3.close()

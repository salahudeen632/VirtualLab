import os
import sys
sys.dont_write_bytecode=True
from types import SimpleNamespace as Namespace
from importlib import import_module
import copy
import pickle
import subprocess
import Scripts.Common.VLFunctions as VLF
from Scripts.Common.VLParallel import VLPool

'''
DA - Data Analysis
'''

def Setup(VL, Runopenmc=True):
    VL.SIM_openmc = "{}/openmc".format(VL.SIM_SCRIPTS)
    VL.openmcData = {}
    openmcDicts = VL.CreateParameters(VL.Parameters_Master, VL.Parameters_Var,'openmc')

    # if either DADicts is empty or RunDA is False we will return
    if not (Runopenmc and openmcDicts): return

    VL.tmpopenmc_DIR = "{}/openmc".format(VL.TEMP_DIR)
    os.makedirs(VL.tmpopenmc_DIR, exist_ok=True)

    for openmcName, ParaDict in openmcDicts.items():
        if not os.path.isfile('{}/{}.py'.format(VL.SIM_openmc,ParaDict['File'])):
            VL.Exit(VLF.ErrorMessage("The file {}/{}.py does not "\
                    "exist".format(VL.SIM_openmc,ParaDict['File'])))

        CALC_DIR = "{}/{}".format(VL.PROJECT_DIR, openmcName)
        openmcDict = {'Name':openmcName,
                 'CALC_DIR':CALC_DIR,
                 'PREdd1':"{}".format(CALC_DIR),
                
                 'Add':"{}/Add".format(CALC_DIR),
                 'TMP_CALC_DIR':"{}/{}".format(VL.tmpopenmc_DIR, openmcName),
                 'Parameters':Namespace(**ParaDict),
                 'Data':{}}

        # Important information can be added to Data during any stage of the
        # data analysis, and this will be saved to the location specified by the
        # value for the __file__ key
        openmcDict['Data'] = {'__file__':"{}/Data.pkl".format(openmcDict['CALC_DIR'])}

        if VL.mode in ('Headless','Continuous'):
            openmcDict['LogFile'] = "{}/Output.log".format(openmcDict['CALC_DIR'])
        else : openmcDict['LogFile'] = None

        os.makedirs(openmcDict["TMP_CALC_DIR"],exist_ok=True)

        VL.openmcData[openmcName] = openmcDict.copy()

def PoolRun(VL, openmcDict):

    Parameters = openmcDict["Parameters"]

    os.makedirs(openmcDict['CALC_DIR'], exist_ok=True)
    VLF.WriteData("{}/Parameters.py".format(openmcDict['CALC_DIR']), Parameters)
    
    openmcmod = import_module(Parameters.File)
    openmcSgl = getattr(openmcmod, 'cadopenmc', None)
    err = openmcSgl(VL,openmcDict)
    return err

def Run(VL):
    if not VL.openmcData: return
    sys.path.insert(0,VL.SIM_openmc)
  
    VL.Logger('\n### Starting Data Analysis ###\n', Print=True)

    Nbopenmc = len(VL.openmcData)
    openmcDicts = list(VL.openmcData.values())

    N = min(VL._NbThreads,Nbopenmc)

    Errorfnc = VLPool(VL,PoolRun,openmcDicts,launcher=VL._Launcher,N=N,onall=True)
    if Errorfnc:
        VL.Exit(VLF.ErrorMessage("The following openmc routine(s) finished with errors:\n{}".format(Errorfnc)))

    VL.Logger('\n### Data Analysis Complete ###',Print=True)
   

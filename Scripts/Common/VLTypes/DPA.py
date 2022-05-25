import os
import sys
sys.dont_write_bytecode=True
from types import SimpleNamespace as Namespace
from importlib import import_module
import copy
import pickle

import Scripts.Common.VLFunctions as VLF
from Scripts.Common.VLParallel import VLPool

'''
DA - Data Analysis
'''

def Setup(VL, RunDPA=True):
    VL.SIM_DPA = "{}/DPA".format(VL.SIM_SCRIPTS)
    VL.DPAData = {}
    DPADicts = VL.CreateParameters(VL.Parameters_Master, VL.Parameters_Var,'DPA')

    # if either DADicts is empty or RunDA is False we will return
    if not (RunDPA and DPADicts): return

    VL.tmpDPA_DIR = "{}/DPA".format(VL.TEMP_DIR)
    os.makedirs(VL.tmpDPA_DIR, exist_ok=True)

    for DPAName, ParaDict in DPADicts.items():
        if not os.path.isfile('{}/{}.py'.format(VL.SIM_DPA,ParaDict['File'])):
            VL.Exit(VLF.ErrorMessage("The file {}/{}.py does not "\
                    "exist".format(VL.SIM_DPA,ParaDict['File'])))

        CALC_DIR = "{}/{}".format(VL.PROJECT_DIR, DPAName)
        DPADict = {'Name':DPAName,
                 'CALC_DIR':CALC_DIR,
                 'PREdd1':"{}".format(CALC_DIR),
                 'PREdd':"{}/inputFiles".format(CALC_DIR),
	         'PREdd2':"{}/evl".format(CALC_DIR),
                 'PREdd3':"{}/F".format(CALC_DIR),
                 'Add':"{}/Add".format(CALC_DIR),
                 'TMP_CALC_DIR':"{}/{}".format(VL.tmpDPA_DIR, DPAName),
                 'Parameters':Namespace(**ParaDict),
                 'Data':{}}

        # Important information can be added to Data during any stage of the
        # data analysis, and this will be saved to the location specified by the
        # value for the __file__ key
        DPADict['Data'] = {'__file__':"{}/Data.pkl".format(DPADict['CALC_DIR'])}

        if VL.mode in ('Headless','Continuous'):
            DPADict['LogFile'] = "{}/Output.log".format(DPADict['CALC_DIR'])
        else : DPADict['LogFile'] = None

        os.makedirs(DPADict["TMP_CALC_DIR"],exist_ok=True)

        VL.DPAData[DPAName] = DPADict.copy()

def PoolRun(VL, DPADict):

    Parameters = DPADict["Parameters"]

    os.makedirs(DPADict['CALC_DIR'], exist_ok=True)
    VLF.WriteData("{}/Parameters.py".format(DPADict['CALC_DIR']), Parameters)
    os.makedirs(DPADict['PREdd'],exist_ok=True)
    os.makedirs(DPADict['PREdd2'],exist_ok=True)
    os.makedirs(DPADict['PREdd3'],exist_ok=True)
    DPAmod = import_module(Parameters.File)
    DPASgl = getattr(DPAmod, 'microstructure', None)
    err = DPASgl(VL,DPADict)
    return err

def Run(VL):
    if not VL.DPAData: return
    sys.path.insert(0,VL.SIM_DPA)

    VL.Logger('\n### Starting Data Analysis ###\n', Print=True)

    NbDPA = len(VL.DPAData)
    DPADicts = list(VL.DPAData.values())

    N = min(VL._NbThreads,NbDPA)

    Errorfnc = VLPool(VL,PoolRun,DPADicts,launcher=VL._Launcher,N=N,onall=True)
    if Errorfnc:
        VL.Exit(VLF.ErrorMessage("The following DA routine(s) finished with errors:\n{}".format(Errorfnc)))

    VL.Logger('\n### Data Analysis Complete ###',Print=True)
   

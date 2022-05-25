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

def Setup(VL, RunDD=True):
    VL.SIM_DD = "{}/DD".format(VL.SIM_SCRIPTS)
    VL.DDData = {}
    DDDicts = VL.CreateParameters(VL.Parameters_Master, VL.Parameters_Var,'DD')

    # if either DADicts is empty or RunDA is False we will return
    if not (RunDD and DDDicts): return

    VL.tmpDD_DIR = "{}/DD".format(VL.TEMP_DIR)
    os.makedirs(VL.tmpDD_DIR, exist_ok=True)

    for DDName, ParaDict in DDDicts.items():
        if not os.path.isfile('{}/{}.py'.format(VL.SIM_DD,ParaDict['File'])):
            VL.Exit(VLF.ErrorMessage("The file {}/{}.py does not "\
                    "exist".format(VL.SIM_DD,ParaDict['File'])))

        CALC_DIR = "{}/{}".format(VL.PROJECT_DIR, DDName)
        DDDict = {'Name':DDName,
                 'CALC_DIR':CALC_DIR,
                 'PREdd1':"{}".format(CALC_DIR),
                 'PREdd':"{}/inputFiles".format(CALC_DIR),
	         'PREdd2':"{}/evl".format(CALC_DIR),
                 'PREdd3':"{}/F".format(CALC_DIR),
                 'Add':"{}/Add".format(CALC_DIR),
                 'TMP_CALC_DIR':"{}/{}".format(VL.tmpDD_DIR, DDName),
                 'Parameters':Namespace(**ParaDict),
                 'Data':{}}

        # Important information can be added to Data during any stage of the
        # data analysis, and this will be saved to the location specified by the
        # value for the __file__ key
        DDDict['Data'] = {'__file__':"{}/Data.pkl".format(DDDict['CALC_DIR'])}

        if VL.mode in ('Headless','Continuous'):
            DDDict['LogFile'] = "{}/Output.log".format(DDDict['CALC_DIR'])
        else : DDDict['LogFile'] = None

        os.makedirs(DDDict["TMP_CALC_DIR"],exist_ok=True)

        VL.DDData[DDName] = DDDict.copy()

def PoolRun(VL, DDDict):

    Parameters = DDDict["Parameters"]

    os.makedirs(DDDict['CALC_DIR'], exist_ok=True)
    VLF.WriteData("{}/Parameters.py".format(DDDict['CALC_DIR']), Parameters)
    os.makedirs(DDDict['PREdd'],exist_ok=True)
    os.makedirs(DDDict['PREdd2'],exist_ok=True)
    os.makedirs(DDDict['PREdd3'],exist_ok=True)
    DDmod = import_module(Parameters.File)
    DDSgl = getattr(DDmod, 'microstructure', None)
    err = DDSgl(VL,DDDict)
    return err

def Run(VL):
    if not VL.DDData: return
    sys.path.insert(0,VL.SIM_DD)

    VL.Logger('\n### Starting Data Analysis ###\n', Print=True)

    NbDD = len(VL.DDData)
    DDDicts = list(VL.DDData.values())

    N = min(VL._NbThreads,NbDD)

    Errorfnc = VLPool(VL,PoolRun,DDDicts,launcher=VL._Launcher,N=N,onall=True)
    if Errorfnc:
        VL.Exit(VLF.ErrorMessage("The following DA routine(s) finished with errors:\n{}".format(Errorfnc)))

    VL.Logger('\n### Data Analysis Complete ###',Print=True)
   

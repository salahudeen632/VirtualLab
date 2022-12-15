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

def Setup(VL, RunDD2=True):
    VL.SIM_DD2 = "{}/DD2".format(VL.SIM_SCRIPTS)
    VL.DD2Data = {}
    DD2Dicts = VL.CreateParameters(VL.Parameters_Master, VL.Parameters_Var,'DD2')

    # if either DADicts is empty or RunDA is False we will return
    if not (RunDD2 and DD2Dicts): return

    VL.tmpDD2_DIR = "{}/DD2".format(VL.TEMP_DIR)
    os.makedirs(VL.tmpDD2_DIR, exist_ok=True)

    for DD2Name, ParaDict in DD2Dicts.items():
        if not os.path.isfile('{}/{}.py'.format(VL.SIM_DD2,ParaDict['File'])):
            VL.Exit(VLF.ErrorMessage("The file {}/{}.py does not "\
                    "exist".format(VL.SIM_DD2,ParaDict['File'])))

        CALC_DIR = "{}/{}".format(VL.PROJECT_DIR, DD2Name)
        DD2Dict = {'Name':DD2Name,
                 'CALC_DIR':CALC_DIR,
                 'PREdd1':"{}".format(CALC_DIR),
                 'PREdd':"{}/inputFiles".format(CALC_DIR),
	         'PREdd2':"{}/evl".format(CALC_DIR),
		 'PREdd6':"{}/E".format(CALC_DIR),
                 'PREdd3':"{}/F".format(CALC_DIR),
		 'PREdd4':"{}/MicrostructureLibrary".format(CALC_DIR),
                 'Add':"{}/Add".format(CALC_DIR),
                 'TMP_CALC_DIR':"{}/{}".format(VL.tmpDD2_DIR, DD2Name),
                 'Parameters':Namespace(**ParaDict),
                 'Data':{}}

        # Important information can be added to Data during any stage of the
        # data analysis, and this will be saved to the location specified by the
        # value for the __file__ key
        DD2Dict['Data'] = {'__file__':"{}/Data.pkl".format(DD2Dict['CALC_DIR'])}

        if VL.mode in ('Headless','Continuous'):
            DD2Dict['LogFile'] = "{}/Output.log".format(DD2Dict['CALC_DIR'])
        else : DD2Dict['LogFile'] = None

        os.makedirs(DD2Dict["TMP_CALC_DIR"],exist_ok=True)

        VL.DD2Data[DD2Name] = DD2Dict.copy()

def PoolRun(VL, DD2Dict):

    Parameters = DD2Dict["Parameters"]

    os.makedirs(DD2Dict['CALC_DIR'], exist_ok=True)
    VLF.WriteData("{}/Parameters.py".format(DD2Dict['CALC_DIR']), Parameters)
    os.makedirs(DD2Dict['PREdd'],exist_ok=True)
    os.makedirs(DD2Dict['PREdd2'],exist_ok=True)
    os.makedirs(DD2Dict['PREdd3'],exist_ok=True)
    os.makedirs(DD2Dict['PREdd4'],exist_ok=True)
    os.makedirs(DD2Dict['PREdd6'],exist_ok=True)
    DD2mod = import_module(Parameters.File)
    DD2Sgl = getattr(DD2mod, 'microstructure2', None)
    err = DD2Sgl(VL,DD2Dict)
    return err

def Run(VL):
    if not VL.DD2Data: return
    sys.path.insert(0,VL.SIM_DD2)

    VL.Logger('\n### Starting Data Analysis ###\n', Print=True)

    NbDD2 = len(VL.DD2Data)
    DD2Dicts = list(VL.DD2Data.values())

    N = min(VL._NbThreads,NbDD2)

    Errorfnc = VLPool(VL,PoolRun,DD2Dicts,launcher=VL._Launcher,N=N,onall=True)
    if Errorfnc:
        VL.Exit(VLF.ErrorMessage("The following DA routine(s) finished with errors:\n{}".format(Errorfnc)))

    VL.Logger('\n### Data Analysis Complete ###',Print=True)
   

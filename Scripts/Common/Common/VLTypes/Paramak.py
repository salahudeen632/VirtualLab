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

def Setup(VL, RunParamak=True):
    VL.SIM_Paramak = "{}/Paramak".format(VL.SIM_SCRIPTS)
    VL.ParamakData = {}
    ParamakDicts = VL.CreateParameters(VL.Parameters_Master, VL.Parameters_Var,'Paramak')

    # if either DADicts is empty or RunDA is False we will return
    if not (RunParamak and ParamakDicts): return

    VL.tmpParamak_DIR = "{}/Paramak".format(VL.TEMP_DIR)
    os.makedirs(VL.tmpParamak_DIR, exist_ok=True)

    for ParamakName, ParaDict in ParamakDicts.items():
        if not os.path.isfile('{}/{}.py'.format(VL.SIM_Paramak,ParaDict['File'])):
            VL.Exit(VLF.ErrorMessage("The file {}/{}.py does not "\
                    "exist".format(VL.SIM_Paramak,ParaDict['File'])))

        CALC_DIR = "{}/{}".format(VL.PROJECT_DIR, ParamakName)
        ParamakDict = {'Name':ParamakName,
                 'CALC_DIR':CALC_DIR,
                 'PREdd1':"{}".format(CALC_DIR),
                
                 'Add':"{}/Add".format(CALC_DIR),
                 'TMP_CALC_DIR':"{}/{}".format(VL.tmpParamak_DIR, ParamakName),
                 'Parameters':Namespace(**ParaDict),
                 'Data':{}}

        # Important information can be added to Data during any stage of the
        # data analysis, and this will be saved to the location specified by the
        # value for the __file__ key
        ParamakDict['Data'] = {'__file__':"{}/Data.pkl".format(ParamakDict['CALC_DIR'])}

        if VL.mode in ('Headless','Continuous'):
            ParamakDict['LogFile'] = "{}/Output.log".format(ParamakDict['CALC_DIR'])
        else : ParamakDict['LogFile'] = None

        os.makedirs(ParamakDict["TMP_CALC_DIR"],exist_ok=True)

        VL.ParamakData[ParamakName] = ParamakDict.copy()

def PoolRun(VL, ParamakDict):

    Parameters = ParamakDict["Parameters"]

    os.makedirs(ParamakDict['CALC_DIR'], exist_ok=True)
    VLF.WriteData("{}/Parameters.py".format(ParamakDict['CALC_DIR']), Parameters)
    
    Paramakmod = import_module(Parameters.File)
    ParamakSgl = getattr(Paramakmod, 'cadparamak', None)
    err = ParamakSgl(VL,ParamakDict)
    return err

def Run(VL):
    if not VL.ParamakData: return
    sys.path.insert(0,VL.SIM_Paramak)
  
    VL.Logger('\n### Starting Data Analysis ###\n', Print=True)

    NbParamak = len(VL.ParamakData)
    ParamakDicts = list(VL.ParamakData.values())

    N = min(VL._NbThreads,NbParamak)

    Errorfnc = VLPool(VL,PoolRun,ParamakDicts,launcher=VL._Launcher,N=N,onall=True)
    if Errorfnc:
        VL.Exit(VLF.ErrorMessage("The following Paramak routine(s) finished with errors:\n{}".format(Errorfnc)))

    VL.Logger('\n### Data Analysis Complete ###',Print=True)
   

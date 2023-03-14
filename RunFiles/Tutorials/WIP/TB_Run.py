#!/usr/bin/env python3
#===============================================================================
# Header
import sys
sys.dont_write_bytecode=True
from Scripts.Common.VirtualLab import VLSetup

#===============================================================================
# Setup

Simulation= 'Tensile'
Project= 'WIP_TensileBenchmark'
Parameters_Master='Parameters'
Parameters_Var= 'Parametric' or None #'Parametric'

#===============================================================================
# Environment

VirtualLab=VLSetup(
           Simulation,
           Project)

VirtualLab.Settings(
           Mode='T',
           Launcher='Process',
           NbJobs=8
           ) #NbThreads=1

VirtualLab.Parameters(
           Parameters_Master,
           Parameters_Var,
           RunMesh = False,
           RunSim = True,
           RunDA = False
           )

VirtualLab.Mesh(
           ShowMesh=False,
           MeshCheck=None)

VirtualLab.Sim(
           RunPreAster=True,
           RunAster=True,
           RunPostAster=True,
           ShowRes=False)

VirtualLab.DA()

VirtualLab.Cleanup()

#!/usr/bin/env python3
#===============================================================================
# Header
import sys
sys.dont_write_bytecode=True
from Scripts.Common.VirtualLab import VLSetup

#===============================================================================
# Setup

Simulation= 'Tensile'
Project= 'TensileBenchmark'
Parameters_Master='Parameters_Damage'
Parameters_Var= '' or None #'Parametric_Damage'


#===============================================================================
# Environment

VirtualLab=VLSetup(
           Simulation,
           Project)

VirtualLab.Settings(
           Mode='Interactive',
           Launcher='Process',
           NbJobs=1
           ) #NbThreads=1

VirtualLab.Parameters(
           Parameters_Master,
           Parameters_Var,
           RunMesh = True,
           RunSim = True,
           RunDA = True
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

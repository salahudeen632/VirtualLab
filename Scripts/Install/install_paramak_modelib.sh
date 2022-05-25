#!/bin/bash

USER_HOME=$(eval echo ~${SUDO_USER})
if [ -f $USER_HOME/.VLprofile ]; then source $USER_HOME/.VLprofile; fi
#########################
cd ${VL_DIR}

git clone https://gitlab.com/libeigen/eigen.git

sudo apt install cmake -y

cd eigen

mkdir build_dir

cd build_dir
cmake source_dir
sudo make install
cd ../..

wget https://registrationcenter-download.intel.com/akdlm/irc_nas/18483/l_onemkl_p_2022.0.2.136.sh

sudo sh ./l_onemkl_p_2022.0.2.136.sh

wget https://boostorg.jfrog.io/artifactory/main/release/1.79.0/source/boost_1_79_0.tar.gz

tar -xzf boost_1_79_0.tar.gz

wget https://github.com/giacomo-po/MoDELib.git

cd MoDELib/tutorials/DislocationDynamics

sudo make install

conda create --name paramak_env python=3.8

conda activate paramak_env

conda install -c cadquery -c conda-forge cadquery=master

conda install -c conda-forge gmsh=4.9.4
conda install -c conda-forge python-gmsh=4.9.4
conda install -c conda-forge 'moab>=5.3.0'

pip install paramak

conda create -n openmc-env openmc

conda activate openmc-env

pip install openmc_tally_unit_converter



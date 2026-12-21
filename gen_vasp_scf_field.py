#!/home/xue.yong/anaconda2/bin/python2.7
import sys
import os
from ase.calculators.vasp import Vasp
import ase.calculators.vasp as vasp_calculator

from ase.io.trajectory import PickleTrajectory
from ase import Atoms
from ase import Atom
from ase.io import read,write
from ase.constraints import FixAtoms
from ase.optimize import BFGSLineSearch
from ase.optimize import BFGS
import numpy as np
import shutil
os.environ["ASE_VASP_COMMAND"]="mpirun -n 32 /home/xue/apps/VASP/vasp.6.3.2-cellcar/bin/vasp_std"
#os.environ['VASP_SCRIPT']='/mnt/parscratch/users/co1lca/run_vasp.py'
os.environ["VASP_PP_PATH"] = '/home/xue/vasp_pseudopotential/'
os.environ["ASE_VASP_VDW"] ='/home/xue/vasp_pseudopotential/'
if len(sys.argv) != 2:
    print("Usage: python script.py <number>")
    sys.exit(1)

# The number is the second argument (first is the script name)
number = sys.argv[1]

elfieldname='field'+str(number)

pwd=os.getcwd()
print(pwd)
dirs = os.listdir( pwd )
for file in dirs:
    if file.endswith('.cif'):
        #print (file)
        b=file.strip('.cif')
        str_m = os.path.join(pwd,str(b))
        if not os.path.isdir(str_m):
            os.mkdir(str_m)
        os.chdir(str_m)
        print(os.path.join(pwd,file))
        scf_dir=os.path.join(pwd,str(b),elfieldname)
        if not os.path.isdir(scf_dir):
            os.mkdir(scf_dir)
        shutil.copy('CONTCAR', scf_dir)
        os.chdir(scf_dir)
        input_m=os.path.join(str_m,"CONTCAR")
        #s2=read('/mnt/parscratch/users/ch1xy/pervoike-md/DP/3d-Cs2InAgCl6.cif')
        s2=read(input_m)

        input_m=os.path.join(pwd,file)
        s2=read(input_m)
        calc = vasp_calculator.Vasp(
            xc='PBE',
            gga='PE',
            # kpts=(kpts1,kpts2,1),
            kpts=(3,3,1),
            ncore=4,
            gamma = True, # Gamma-centered (defaults to Monkhorst-Pack)
            ldipol = True,
            idipol=3,
            ismear=0,
            algo = 'very fast',
            nelm=250,
            encut=550,
            sigma = 0.05,
            ibrion=-1,
            lorbit=12,
            potim=0.5,

            efield=float(number),
            ispin=1,
            nsw=0,
            ediffg=1E-2,  # forces
            ediff=1e-6,  #energy conv. both of these are for the internal relaxation, ie nsw
            prec='accurate',
            #lwave=False,
            #lcharg=False,
            setups={'Ni': '_pv'}
        )
        try:
            s2.calc = calc
            #s2.set_calculator(calc)
            exect=Vasp.calculate(calc,s2)
        except:
            print(f"An error occurred")
        os.chdir(pwd)

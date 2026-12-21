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
        input_m=os.path.join(pwd,file)
        s2=read(input_m)
        # s2=s2*(1,2,1)
        # cell=s2.get_cell()
        # cell[2][2]=20.0
        # s2.set_cell(cell)
        f = open("CELLCAR", "w")
        f.write("1 0 0 \n")
        f.write("0 1 0\n")
        f.write("0 0 0\n")
        f.close()

        # fixed_atoms = FixAtoms(indices=[atom.index for atom in s2 if atom.z < 16])
        #s2.set_constraint(fixed_atoms)

        calc = vasp_calculator.Vasp(
            xc='PBE',
            gga='PE',
            # kpts=(kpts1,kpts2,1),
            kpts=(1,1,1),
            ncore=4,
            gamma = True, # Gamma-centered (defaults to Monkhorst-Pack)

            ismear=0,
            algo = 'very fast',
            nelm=250,
            encut=550,
            sigma = 0.05,
            ibrion=2,
            lorbit=12,
            potim=0.5,
            isif=3,
            ispin=1,
            nsw=900,
            ediffg=1E-2,  # forces
            ediff=1e-6,  #energy conv. both of these are for the internal relaxation, ie nsw
            prec='accurate',
            ivdw = 12,
            #icorelevel=2,
            #clnt=1,
            #cln=1,
            #cll=0,
            #clz=1.0,
            #ch_lspec=True,
            #ch_sigma=0.5,
            #nbands=300,
            #lreal=A,
            lwave=False,
            lcharg=False,
            setups={'Ni': '_pv'}
        )
        try:
            s2.set_calculator(calc)
            exect=Vasp.calculate(calc,s2)
        except:
            print(f"An error occurred")
        os.chdir(pwd)

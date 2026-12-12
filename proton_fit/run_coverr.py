from pathlib import Path
import subprocess,sys
p=Path(__file__).resolve().parent
f=p/'results/z12/all_sumrules_leastsq_Q21000_z12_gb5_t0fix7.dat'
subprocess.run([sys.executable,str(p/'FF_sumrules_coverr.py'),'1000',str(f),str(f.with_name('out_'+f.name)),'1'],check=True)

from pathlib import Path
import subprocess,sys
p=Path(__file__).resolve().parent
ff={1:'GEn',2:'GMn'}[int(sys.argv[1])]
f=p/f'results/z10/world_sumrules_leastsq_Q21000_z10_gb5_t0fix7_{ff}.dat'
subprocess.run([sys.executable,str(p/'neut_FF_sumrules_coverr.py'),'1000',str(f),str(f.with_name('out_'+f.name))],check=True)

"""Refresh plotting tables from the packaged fit results."""
from pathlib import Path
import shutil,numpy as np,json,hashlib
b=Path(__file__).resolve().parent
p=b/'ff_three_sets';d=p/'plotdata/final';d.mkdir(parents=True,exist_ok=True)
sources={}
f=b/'proton_fit/results/z12/out_all_sumrules_leastsq_Q21000_z12_gb5_t0fix7.dat'
shutil.copy(f,d/'proton_lookup.dat');sources['proton']=str(f.relative_to(b))
for ff in ['GEn','GMn']:
 f=b/f'neutron_fit/results/z10/out_world_sumrules_leastsq_Q21000_z10_gb5_t0fix7_{ff}.dat'
 a=np.loadtxt(f);shutil.copy(f,d/f'{ff}_lookup_absolute.dat')
 if ff=='GEn':shutil.copy(f,d/'GEn_lookup.dat')
 else:np.savetxt(d/'GMn_lookup.dat',np.column_stack([a[:,0],a[:,2]/(-1.91304272*a[:,4]),a[:,3]/(1.91304272*a[:,4])]),delimiter=',',header='Q2_GeV2,GMn_muGD,dGMn_muGD',comments='',fmt='%.20e')
 sources[ff]=str(f.relative_to(b))
for ff,fn in [('GEn','GLOBFIT17_gen_feb07.out'),('GMn','GLOBFIT17_gmn_feb07.out')]:shutil.copy(b/'neutron_fit/data'/fn,p/f'data/neutron/World_{ff}.dat')
shutil.copy(b/'proton_fit/data/World_GEpGMp_Polarization.dat',p/'data/proton/World_Polarization.dat')
shutil.copy(b/'neutron_fit/data/Tritium_GMn_2024.dat',d/'Tritium_GMn_points.dat')
sources['sha256']={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in d.glob('*.dat')}
(d/'sources.json').write_text(json.dumps(sources,indent=2))

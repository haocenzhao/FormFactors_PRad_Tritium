"""Final form-factor plots. Generated from plot_new.ipynb; PDF output only."""
from pathlib import Path
import os,sys,tempfile
os.environ['MPLBACKEND']='Agg'
os.environ['MPLCONFIGDIR']=tempfile.mkdtemp(prefix='ff_final_plot_')
sys.path.insert(0,str(Path(__file__).resolve().parent))
os.chdir(Path(__file__).resolve().parent)

# %% Notebook cell 1
### Load Python Lib##### 
### plot_FFcompsr_Q2max.py
### Plot form factor ratios vs. Q^2max for fits w/, w/o sum rules with stat errors.
########
import numpy as np
from math import *
import matplotlib.pyplot as plt
from matplotlib import rc
from matplotlib.ticker import FixedLocator, MultipleLocator, FormatStrFormatter
import os, sys, traceback

## Use LaTeX font.
# plt.rc('text', usetex=True)
# plt.rc('font',**{'family':'serif','serif':['DejaVu Serif'],'size':20})
# Use LaTeX-like font, but do NOT use external LaTeX
plt.rc('text', usetex=False)
plt.rc('font', **{
    'family': 'serif',
    'serif': ['DejaVu Serif'],
    'size': 20
})
plt.rcParams['mathtext.fontset'] = 'dejavuserif'


import matplotlib.font_manager as font_manager
font_prop = font_manager.FontProperties( size=12)
Q2plot=1000

# ----------------------------------------------------------------------
# Notebook-wide plot registry.  Individual PNG output is disabled;
# the final cell exports the registered Figure objects to one labeled PDF.
# ----------------------------------------------------------------------
from pathlib import Path
from matplotlib.backends.backend_pdf import PdfPages

PLOT_SPECS = [
    ('Proton_GEGD', r'Proton: $G_E^p/G_D$'),
    ('Proton_GMGD', r'Proton: $G_M^p/(\mu_pG_D)$'),
    ('Proton_GEGM', r'Proton: $\mu_pG_E^p/G_M^p$'),
    ('Proton_F1F2_Unscaled_3x2', r'Proton: $F_1^p$ and $F_2^p$'),
    ('Proton_F1F2_3x2', r'Proton: $Q^4F_1^p$ and $Q^6F_2^p$'),
    ('Proton_F2F1_Unscaled_Comparison', r'Proton: $F_2^p/F_1^p$ comparison'),
    ('Proton_F2F1_Comparison', r'Proton: $Q^2F_2^p/F_1^p$ comparison'),
    ('Neutron_GEGD_World', r'Neutron: $G_E^n/G_D$'),
    ('Neutron_GMGD_Tritium', r'Neutron: $G_M^n/(\mu_nG_D)$'),
    ('Neutron_F1F2_Unscaled_3x2_Individual_World_Tritium', r'Neutron: individual fits for $F_1^n$ and $F_2^n$'),
    ('Neutron_F1F2_Unscaled_4x2_Comparisons_World_Tritium', r'Neutron: fit comparisons and relative uncertainties for $F_1^n$ and $F_2^n$'),
    ('Neutron_F1F2_3x2_Individual_World_Tritium', r'Neutron: individual fits for $Q^4F_1^n$ and $Q^6F_2^n$'),
    ('Neutron_F1F2_4x2_Comparisons_World_Tritium', r'Neutron: fit comparisons and relative uncertainties for $Q^4F_1^n$ and $Q^6F_2^n$'),
    ('Neutron_F2F1_Unscaled_2x3_World_Tritium', r'Neutron: $F_2^n/F_1^n$ individual fits and comparisons'),
    ('Neutron_F2F1_2x3_World_Tritium', r'Neutron: $Q^2F_2^n/F_1^n$ individual fits and comparisons'),
    ('Quarks_GE_6panel', r'Flavor separation: $G_E^{u/d}$ vs $Q^2$'),
    ('Quarks_GE_Z_6panel', r'Flavor separation: $G_E^{u/d}$ vs $z$'),
    ('Quarks_GM_6panel', r'Flavor separation: $G_M^{u/d}$ vs $Q^2$'),
    ('Quarks_GErat_6panel', r'Flavor separation: normalized $G_E^{u/d}$ vs $Q^2$'),
    ('Quarks_GErat_log_6panel', r'Flavor separation: normalized $G_E^{u/d}$ vs $Q^2$ (log scale)'),
    ('Quarks_GMrat_6panel', r'Flavor separation: normalized $G_M^{u/d}$ vs $Q^2$'),
    ('Quarks_GMrat_log_6panel', r'Flavor separation: normalized $G_M^{u/d}$ vs $Q^2$ (log scale)'),
    ('Quarks_F1_6panel', r'Flavor separation: $F_1^{u/d}$ vs $Q^2$'),
    ('Quarks_F1rat_6panel', r'Flavor separation: $Q^4F_1^{u/d}$ vs $Q^2$'),
    ('Quarks_F1rat_log_6panel', r'Flavor separation: $Q^4F_1^{u/d}$ vs $Q^2$ (log scale)'),
    ('Quarks_F2_6panel', r'Flavor separation: physical $F_2^{u/d}$ vs $Q^2$'),
    ('Quarks_F2rat_6panel', r'Flavor separation: $Q^4F_2^{u/d}/\kappa_{u/d}$ vs $Q^2$'),
    ('Quarks_F2rat_log_6panel', r'Flavor separation: $Q^4F_2^{u/d}/\kappa_{u/d}$ vs $Q^2$ (log scale)'),
    ('Quarks_F1F2_8panel', r'Flavor separation: $F_2^{u/d}/(\kappa_{u/d}F_1^{u/d})$ and relative uncertainty'),
    ('Quarks_F1F2_log_8panel', r'Flavor separation: $F_2^{u/d}/(\kappa_{u/d}F_1^{u/d})$ and relative uncertainty (log scale)'),
    ('Quarks_F1F2_du_ratio_6panel', r'Flavor separation: $F_1^d/F_1^u$ and $F_2^d/F_2^u$'),
    ('Quarks_F1F2_du_ratio_log_6panel', r'Flavor separation: $F_1^d/F_1^u$ and $F_2^d/F_2^u$ (log scale)'),
    ('Quarks_F2uF1u_6panel', r'Flavor separation: $F_2^u/F_1^u$'),
    ('Quarks_F2dF1d_6panel', r'Flavor separation: $F_2^d/F_1^d$'),
]
PLOT_TITLES = dict(PLOT_SPECS)
PLOT_FIGURES = {}


def save_notebook_figure(figure, plot_key, dpi=180):
    """Register a figure for the combined PDF; no PNG files are written."""
    if plot_key not in PLOT_TITLES:
        raise KeyError(f'Unregistered plot: {plot_key}')
    # Optional PNG output (disabled by request):
    # figure.savefig(Path(plot_key + '.png'), dpi=dpi, bbox_inches='tight')
    PLOT_FIGURES[plot_key] = figure


def calibrated_lookup_error(q2, new_fit_error, old_total_q2, old_total_error,
                            old_fit_q2, old_fit_error):
    """Retain the notebook's sqrt(abs(old total^2-old fit^2+new fit^2)) rule."""
    logq = np.log(np.asarray(q2, dtype=float))
    old_total_var = np.interp(logq, np.log(old_total_q2), np.asarray(old_total_error)**2)
    old_fit_var = np.interp(logq, np.log(old_fit_q2), np.asarray(old_fit_error)**2)
    return np.sqrt(np.abs(old_total_var-old_fit_var+np.asarray(new_fit_error)**2))


# %% Notebook cell 2
## Dipole FF
Lambda2 = 0.71
def GD(Q2):
    return 1./(1+Q2/Lambda2)**2

GEp0 = 1
GMp0 = 2.792847356
GEn0 = 1.0 #should be zero but we normalized to GD so I set it to be 1
GMn0 = -1.91304272
Mass_p = 0.938272
Mass_n = 0.939566

# %% Notebook cell 3
Q2_max= 50
Q2_min = 1e-2

# %% Notebook cell 5
##Load Q2max=1000 Fitting results#{{{
filename='./plotdata/reference/proton_lookup.dat'
# filename='out_org_sumrules_leastsq_Q21000_z12_gb5_t0fix7.dat'

if os.path.isfile(filename):
    print('file exist', filename)

fitlines = open(filename, 'r').readlines()

##Extract results from text file for non-sum rule fits.
N = 2000
Q2 = np.zeros(N, dtype=float)
# Z = np.zeros(N, dtype=float)
GE_fit = np.zeros(N, dtype=float)
GE_pos = np.zeros(N, dtype=float)
GE_neg = np.zeros(N, dtype=float)
GM_fit = np.zeros(N, dtype=float)
GM_pos = np.zeros(N, dtype=float)
GM_neg = np.zeros(N, dtype=float)
GE_fit_rat = np.zeros(N, dtype=float)
GE_pos_rat = np.zeros(N, dtype=float)
GE_neg_rat = np.zeros(N, dtype=float)
GM_fit_rat = np.zeros(N, dtype=float)
GM_pos_rat = np.zeros(N, dtype=float)
GM_neg_rat = np.zeros(N, dtype=float)
GEGM_fit_rat = np.zeros(N, dtype=float)
GEGM_pos_rat = np.zeros(N, dtype=float)
GEGM_neg_rat = np.zeros(N, dtype=float)
GE_err_rat = np.zeros(N, dtype=float)
GM_err_rat = np.zeros(N, dtype=float)
GEGM_err = np.zeros(N, dtype=float)
GEd = np.zeros(N, dtype=float)
GMd = np.zeros(N, dtype=float)

dGEGD = np.zeros(N, dtype=float)
dGMGD = np.zeros(N, dtype=float)
dGEGM = np.zeros(N, dtype=float)

from GetFF import *

for i in range(0,N):

    values = fitlines[i+1].split()
    #if float(values[0]) > Q2plot:
    #    break
           
    Q2[i]=float(values[0])
#    Z[i]=float(values[1])
    GE_fit_rat[i]=float(values[1])
    GE_err_rat[i] = abs(float(values[2]) ) #/ abs(float(values[2]))
    dGEGD[i] = abs(float(values[3]) )
    GM_fit_rat[i]=float(values[4])
    GM_err_rat[i] = abs(float(values[5]) ) #/ abs(float(values[4]))
    dGMGD[i] = abs(float(values[6]) )  
       
    GE_fit_rat[i], dGEGD[i] = GetFF(1, Q2[i]) 
    GM_fit_rat[i], dGMGD[i] = GetFF(2, Q2[i]) 
        
    #dGEGD[i] = dG_RH(Q2[i], Einf_GEp, c0_GEp5, c_GEp5, d_GEp5, L_GEp5 ) 
    #dGMGD[i] = dG_RH(Q2[i], Einf_GMp, c0_GMp5, c_GMp5, d_GMp5, L_GMp5 ) 
    #dGEGD[i] = dG_RH(Q2[i], Einf_GEp, c0_GEp, c_GEp, d_GEp, L_GEp ) / abs(GEp0)
    #dGMGD[i] = dG_RH(Q2[i], Einf_GMp, c0_GMp, c_GMp, d_GMp, L_GMp ) / abs(GMp0)
    
    GE_pos_rat[i] = GE_fit_rat[i] + dGEGD[i]
    GE_neg_rat[i] = GE_fit_rat[i] - dGEGD[i]
    GM_pos_rat[i] = GM_fit_rat[i] + dGMGD[i]
    GM_neg_rat[i] = GM_fit_rat[i] - dGMGD[i]
    
    GEd[i] = GD(Q2[i]) * GEp0
    GMd[i] = GD(Q2[i]) * GMp0
    
    GE_fit[i]=GE_fit_rat[i] * GEd[i]
    GM_fit[i]=GM_fit_rat[i] * GMd[i]
    GE_pos[i] = GE_fit[i] + dGEGD[i]* GEd[i]
    GE_neg[i] = GE_fit[i] - dGEGD[i]* GEd[i]  
    GM_pos[i] = GM_fit[i] + dGMGD[i]* GMd[i]
    GM_neg[i] = GM_fit[i] - dGMGD[i]* GMd[i]
   
    GEGM_fit_rat[i] = GE_fit_rat[i] / GM_fit_rat[i]
    GEGM_err[i] = GEGM_fit_rat[i]* sqrt((GE_err_rat[i]/GE_fit_rat[i])**2 + (GM_err_rat[i]/GM_fit_rat[i])**2)    
    dGEGM[i] = GEGM_fit_rat[i] * sqrt( (dGEGD[i]/GE_fit_rat[i])**2 + (dGMGD[i]/GM_fit_rat[i])**2 )
    GEGM_pos_rat[i] = GEGM_fit_rat[i]+abs(dGEGM[i])
    GEGM_neg_rat[i] = GEGM_fit_rat[i]-abs(dGEGM[i])

#     if (GEGM_fit_rat[i]<0):
#         GEGM_pos_rat[i] = GEGM_fit_rat[i]-GEGM_err[i]
#         GEGM_neg_rat[i] = GEGM_fit_rat[i]+GEGM_err[i]
#         dGEGM_pos[i] = GEGM_fit_rat[i]-dGEGM[i]
#         dGEGM_neg[i] = GEGM_fit_rat[i]+dGEGM[i]    
        
print(dGEGD) 
print(dGMGD)       
tcut=0.0779191396
t0 = -0.7

# %% Notebook cell 7
# Load New world fitting results without corrections
# filename='./plotdata/final_fit_updated/out_all_sumrules_leastsq_Q21000_z12_gb5_t0fix7.dat' #Prof. Ye's Fitting results without PRad data
filename='./plotdata/reference/proton_fit_lookup.dat' #Prof. Ye's Fitting results without PRad data
if os.path.isfile(filename):
    print('file exist', filename)

fitlines = open(filename, 'r').readlines()

##Extract results from text file for non-sum rule fits.
N = 2000
Q2_new = np.zeros(N, dtype=float)
Z = np.zeros(N, dtype=float)
GE_fit_new = np.zeros(N, dtype=float) #GEp
GE_pos_new = np.zeros(N, dtype=float) 
GE_neg_new = np.zeros(N, dtype=float)
GM_fit_new = np.zeros(N, dtype=float) #GMp
GM_pos_new = np.zeros(N, dtype=float)
GM_neg_new = np.zeros(N, dtype=float)
GE_fit_rat_new = np.zeros(N, dtype=float) #GEp/GD
GE_pos_rat_new = np.zeros(N, dtype=float)
GE_neg_rat_new = np.zeros(N, dtype=float)
GM_fit_rat_new = np.zeros(N, dtype=float) #GMp/mupGD
GM_pos_rat_new = np.zeros(N, dtype=float)
GM_neg_rat_new = np.zeros(N, dtype=float)
GEGM_fit_rat_new = np.zeros(N, dtype=float) #mupGEp/GMp
GEGM_pos_rat_new = np.zeros(N, dtype=float)
GEGM_neg_rat_new = np.zeros(N, dtype=float)
GE_err_new = np.zeros(N, dtype=float) #d(GEp)
GM_err_new = np.zeros(N, dtype=float) #d(GMp)
GE_err_rat_new = np.zeros(N, dtype=float) #d(GEp/GD)
GM_err_rat_new = np.zeros(N, dtype=float) #d(GMp/mupGD)
GEGM_err_new = np.zeros(N, dtype=float) #d(mupGEp/GMp)
GEd_new = np.zeros(N, dtype=float) #GD*GEp(0)=GD
GMd_new = np.zeros(N, dtype=float) #GD*GM(0)=GD*mup

dGEGD_new = np.zeros(N, dtype=float) #delta(GEp/GD), dGEGD * GEd = GE_err
dGMGD_new = np.zeros(N, dtype=float) # dGMGD * GMd = GM_err
dGEGM_new = np.zeros(N, dtype=float) # dGEGM = GEGM_fit_rat*sqrt((dGEGD/GE_fit_rat)**2 + (dGMGD/GM_fit_rat)**2)

for i in range(0, N):
    values = fitlines[i + 3].split()
           
    Q2_new[i]=float(values[0])
    Z[i]=float(values[1])
    GE_fit_new[i]=float(values[2])
    GE_err_new[i] = abs(float(values[3]) ) 
    GM_fit_new[i]=float(values[4])
    GM_err_new[i] = abs(float(values[5]) ) 
    GE_fit_rat_new[i]=float(values[6])
    GE_err_rat_new[i]=abs(float(values[7]) )
    GM_fit_rat_new[i]=float(values[8])
    GM_err_rat_new[i]=abs(float(values[9]) )
    GEGM_fit_rat_new[i]=float(values[10])
    GEGM_err_new[i]=abs(float(values[11]) )
       
    
    GE_pos_rat_new[i] = GE_fit_rat_new[i] + GE_err_rat_new[i]
    GE_neg_rat_new[i] = GE_fit_rat_new[i] - GE_err_rat_new[i]
    GM_pos_rat_new[i] = GM_fit_rat_new[i] + GM_err_rat_new[i]
    GM_neg_rat_new[i] = GM_fit_rat_new[i] - GM_err_rat_new[i]
    
    GEd_new[i] = GD(Q2[i]) * GEp0
    GMd_new[i] = GD(Q2[i]) * GMp0
    
    GE_pos_new[i] = GE_fit_new[i] + GE_err_new[i]
    GE_neg_new[i] = GE_fit_new[i] - GE_err_new[i]
    GM_pos_new[i] = GM_fit_new[i] + GM_err_new[i]
    GM_neg_new[i] = GM_fit_new[i] - GM_err_new[i]
   

    GEGM_pos_rat_new[i] = GEGM_fit_rat_new[i]+GEGM_err_new[i]
    GEGM_neg_rat_new[i] = GEGM_fit_rat_new[i]-GEGM_err_new[i]

        


# %% Notebook cell 9
## Load Q2max=1000 updated fitting results (keep original arrays + add calibrated arrays)#{{{
filename = './plotdata/final/proton_lookup.dat'  # Final World + PRad fit

if os.path.isfile(filename):
    print('file exist', filename)

fitlines = open(filename, 'r').readlines()

N = 2000

# ----------------------------
# Original arrays (values are read from the .dat file)
# ----------------------------
Q2_updated = np.zeros(N, dtype=float)                 # Q^2 [GeV^2]
Z_updated  = np.zeros(N, dtype=float)                

GE_fit_updated = np.zeros(N, dtype=float)             # G_E^p(Q^2)
GE_pos_updated = np.zeros(N, dtype=float)             # G_E^p(Q^2) + dG_E^p
GE_neg_updated = np.zeros(N, dtype=float)             # G_E^p(Q^2) - dG_E^p

GM_fit_updated = np.zeros(N, dtype=float)             # G_M^p(Q^2)
GM_pos_updated = np.zeros(N, dtype=float)             # G_M^p(Q^2) + dG_M^p
GM_neg_updated = np.zeros(N, dtype=float)             # G_M^p(Q^2) - dG_M^p

GE_fit_rat_updated = np.zeros(N, dtype=float)         # G_E^p / (G_E^p(0)*G_D)
GE_pos_rat_updated = np.zeros(N, dtype=float)         
GE_neg_rat_updated = np.zeros(N, dtype=float)         

GM_fit_rat_updated = np.zeros(N, dtype=float)         # G_M^p / (G_M^p(0)*G_D)
GM_pos_rat_updated = np.zeros(N, dtype=float)         
GM_neg_rat_updated = np.zeros(N, dtype=float)         

GEGM_fit_rat_updated = np.zeros(N, dtype=float)       # (G_E^p/(G_E^p(0)G_D)) / (G_M^p/(G_M^p(0)G_D))
GEGM_pos_rat_updated = np.zeros(N, dtype=float)       
GEGM_neg_rat_updated = np.zeros(N, dtype=float)       

GE_err_updated = np.zeros(N, dtype=float)             # dG_E^p(Q^2)
GM_err_updated = np.zeros(N, dtype=float)             # dG_M^p(Q^2)

GE_err_rat_updated = np.zeros(N, dtype=float)         # d[ G_E^p/(G_E^p(0)G_D) ] from table
GM_err_rat_updated = np.zeros(N, dtype=float)         # d[ G_M^p/(G_M^p(0)G_D) ] from table

GEGM_err_updated = np.zeros(N, dtype=float)           # d[GE/GM ratio] from table

GEd_updated = np.zeros(N, dtype=float)                # G_E^p(0)*G_D(Q^2) = G_D(Q^2)
GMd_updated = np.zeros(N, dtype=float)                # G_M^p(0)*G_D(Q^2) = mu_p*G_D(Q^2)


# ----------------------------
# Calibrated arrays (lookup central values and combined uncertainties)
# ----------------------------
GE_fit_updated_cali = np.zeros(N, dtype=float)        # Calibrated G_E^p(Q^2)
GE_pos_updated_cali = np.zeros(N, dtype=float)        # Calibrated G_E^p(Q^2) + dG_E^p
GE_neg_updated_cali = np.zeros(N, dtype=float)        # Calibrated G_E^p(Q^2) - dG_E^p

GM_fit_updated_cali = np.zeros(N, dtype=float)        # Calibrated G_M^p(Q^2)
GM_pos_updated_cali = np.zeros(N, dtype=float)        # Calibrated G_M^p(Q^2) + dG_M^p
GM_neg_updated_cali = np.zeros(N, dtype=float)        # Calibrated G_M^p(Q^2) - dG_M^p

GE_fit_rat_updated_cali = np.zeros(N, dtype=float)    # Calibrated G_E^p/(G_E^p(0)G_D)
GE_pos_rat_updated_cali = np.zeros(N, dtype=float)    # central + d[ratio]
GE_neg_rat_updated_cali = np.zeros(N, dtype=float)    # central - d[ratio]

GM_fit_rat_updated_cali = np.zeros(N, dtype=float)    # Calibrated G_M^p/(G_M^p(0)G_D)
GM_pos_rat_updated_cali = np.zeros(N, dtype=float)    # central + d[ratio]
GM_neg_rat_updated_cali = np.zeros(N, dtype=float)    # central - d[ratio]

GE_err_updated_cali = np.zeros(N, dtype=float)        # Calibrated dG_E^p(Q^2)
GM_err_updated_cali = np.zeros(N, dtype=float)        # Calibrated dG_M^p(Q^2)

dGEGD_updated_cali = np.zeros(N, dtype=float)         # Calibrated d[ G_E^p/(G_E^p(0)G_D) ]
dGMGD_updated_cali = np.zeros(N, dtype=float)         # Calibrated d[ G_M^p/(G_M^p(0)G_D) ]

GEGM_fit_rat_updated_cali = np.zeros(N, dtype=float)  # Calibrated ratio: (GEp/(GEp0 GD)) / (GMp/(GMp0 GD))
GEGM_pos_rat_updated_cali = np.zeros(N, dtype=float)  # central + d[ratio]
GEGM_neg_rat_updated_cali = np.zeros(N, dtype=float)  # central - d[ratio]
dGEGM_updated_cali = np.zeros(N, dtype=float)         # Calibrated d[GE/GM ratio] (propagated)

# Updated parameterization from the fitted proton lookup

for i in range(0, N):
    values = fitlines[i + 1].split()

    # Read updated fit table columns
    Q2_updated[i] = float(values[0])
    Z_updated[i]  = float(values[1])

    GE_fit_updated[i] = float(values[2])
    GE_err_updated[i] = abs(float(values[3]))

    GM_fit_updated[i] = float(values[4])
    GM_err_updated[i] = abs(float(values[5]))

    GE_fit_rat_updated[i] = float(values[6])
    GE_err_rat_updated[i] = abs(float(values[7]))

    GM_fit_rat_updated[i] = float(values[8])
    GM_err_rat_updated[i] = abs(float(values[9]))

    GEGM_fit_rat_updated[i] = float(values[10])
    GEGM_err_updated[i]     = abs(float(values[11]))

    # Construct envelopes from table-reported uncertainties
    GE_pos_rat_updated[i] = GE_fit_rat_updated[i] + GE_err_rat_updated[i]
    GE_neg_rat_updated[i] = GE_fit_rat_updated[i] - GE_err_rat_updated[i]
    GM_pos_rat_updated[i] = GM_fit_rat_updated[i] + GM_err_rat_updated[i]
    GM_neg_rat_updated[i] = GM_fit_rat_updated[i] - GM_err_rat_updated[i]

    GEd_updated[i] = GD(Q2_updated[i]) * GEp0
    GMd_updated[i] = GD(Q2_updated[i]) * GMp0

    GE_pos_updated[i] = GE_fit_updated[i] + GE_err_updated[i]
    GE_neg_updated[i] = GE_fit_updated[i] - GE_err_updated[i]
    GM_pos_updated[i] = GM_fit_updated[i] + GM_err_updated[i]
    GM_neg_updated[i] = GM_fit_updated[i] - GM_err_updated[i]

    GEGM_pos_rat_updated[i] = GEGM_fit_rat_updated[i] + GEGM_err_updated[i]
    GEGM_neg_rat_updated[i] = GEGM_fit_rat_updated[i] - GEGM_err_updated[i]

    # Recompute GEp/GMp ratios and uncertainties using updated GetFF (calibrated set)
    # GE_fit_rat_updated_cali[i], dGEGD_updated_cali[i] = GetFF(1, Q2_updated[i])
    # GM_fit_rat_updated_cali[i], dGMGD_updated_cali[i] = GetFF(2, Q2_updated[i])
    
    GE_fit_rat_updated_cali[i] = GE_fit_rat_updated[i]
    GM_fit_rat_updated_cali[i] = GM_fit_rat_updated[i]


#final_err = sqrt(|old_err^2 - old_fit_err^2 + new_fit_err^2|){{{
    dGEGD_updated_cali[i] = calibrated_lookup_error(Q2_updated[i], GE_err_rat_updated[i], Q2, dGEGD, Q2_new, GE_err_rat_new)
    dGMGD_updated_cali[i] = calibrated_lookup_error(Q2_updated[i], GM_err_rat_updated[i], Q2, dGMGD, Q2_new, GM_err_rat_new)
########}}}


    GE_pos_rat_updated_cali[i] = GE_fit_rat_updated_cali[i] + dGEGD_updated_cali[i]
    GE_neg_rat_updated_cali[i] = GE_fit_rat_updated_cali[i] - dGEGD_updated_cali[i]
    GM_pos_rat_updated_cali[i] = GM_fit_rat_updated_cali[i] + dGMGD_updated_cali[i]
    GM_neg_rat_updated_cali[i] = GM_fit_rat_updated_cali[i] - dGMGD_updated_cali[i]

    # Convert calibrated ratios to absolute G(Q^2) and absolute uncertainties
    GE_fit_updated_cali[i] = GE_fit_rat_updated_cali[i] * GD(Q2_updated[i]) * GEp0
    GM_fit_updated_cali[i] = GM_fit_rat_updated_cali[i] * GD(Q2_updated[i]) * GMp0

    GE_err_updated_cali[i] = dGEGD_updated_cali[i] * GD(Q2_updated[i]) * GEp0
    GM_err_updated_cali[i] = dGMGD_updated_cali[i] * GD(Q2_updated[i]) * GMp0

    GE_pos_updated_cali[i] = GE_fit_updated_cali[i] + GE_err_updated_cali[i]
    GE_neg_updated_cali[i] = GE_fit_updated_cali[i] - GE_err_updated_cali[i]
    GM_pos_updated_cali[i] = GM_fit_updated_cali[i] + GM_err_updated_cali[i]
    GM_neg_updated_cali[i] = GM_fit_updated_cali[i] - GM_err_updated_cali[i]

    # Propagate calibrated ratio uncertainty (no guard; assume non-zero ratios)
    GEGM_fit_rat_updated_cali[i] = GE_fit_rat_updated_cali[i] / GM_fit_rat_updated_cali[i]
    dGEGM_updated_cali[i] = GEGM_fit_rat_updated_cali[i] * sqrt(
        (dGEGD_updated_cali[i] / GE_fit_rat_updated_cali[i]) ** 2
        + (dGMGD_updated_cali[i] / GM_fit_rat_updated_cali[i]) ** 2
    )
    GEGM_pos_rat_updated_cali[i] = GEGM_fit_rat_updated_cali[i] + abs(dGEGM_updated_cali[i])
    GEGM_neg_rat_updated_cali[i] = GEGM_fit_rat_updated_cali[i] - abs(dGEGM_updated_cali[i])

tcut = 0.0779191396
t0 = -0.7
## }}}

# %% Notebook cell 10
# ============================
# Save updated fit results to a .dat file
# Rewrite the whole file every run
# ============================

os.makedirs('./plotdata/final', exist_ok=True)

output_filename = './plotdata/final/proton_calibrated.dat'

with open(output_filename, 'w') as fout:
    # header
    fout.write(
        '# Q2 z '
        'GE_fit_updated GE_fit_rat_updated dGEGD_updated '
        'GM_fit_updated GM_fit_rat_updated dGMGD_updated '
        'GEGM_fit_rat_updated dGEGM_updated\n'
    )

    # data rows
    for i in range(N):
        fout.write(
            f'{Q2_updated[i]:.10e} '
            f'{Z_updated[i]:.10e} '
            f'{GE_fit_updated[i]:.10e} '
            f'{GE_fit_rat_updated[i]:.10e} '
            f'{dGEGD_updated_cali[i]:.10e} '
            f'{GM_fit_updated[i]:.10e} '
            f'{GM_fit_rat_updated[i]:.10e} '
            f'{dGMGD_updated_cali[i]:.10e} '
            f'{GEGM_fit_rat_updated_cali[i]:.10e} '
            f'{dGEGM_updated_cali[i]:.10e}\n'
        )

print(f'Calibrated proton lookup saved to: {output_filename}')

# %% Notebook cell 12
## Load GE&GM world data
## from John's paper Phy. Rev. C 76 035205(2007)
#########################{{{
def loadGEGM(Q2_max):
    fitlines = open('./data/proton/old/GEGM_John.dat', 'r').readlines()
    N=len(fitlines)-1
    Q2=np.zeros(N, dtype=float)
    zdata=np.zeros(N, dtype=float)
    GEdip=np.zeros(N, dtype=float)
    dGEdip=np.zeros(N, dtype=float)
    GMdip=np.zeros(N, dtype=float)
    dGMdip=np.zeros(N, dtype=float)
    GEGMdip=np.zeros(N, dtype=float)
    dGEGMdip=np.zeros(N, dtype=float)
    Gdip=np.zeros(N, dtype=float)
    for i in range(0,len(fitlines)-1):
        values = fitlines[i+1].split()
        try:#eliminates descriptions in 1st line of file
            Q2test=float(values[0])
        except:
            continue

        #if Q2test>Q2_max:
        #    continue

        Q2[i]=float(values[0])
        Gdip[i] = GD(Q2[i])
        zdata[i] = (sqrt(1.+Q2[i]/tcut)-sqrt(1.-t0/tcut))/(sqrt(1.+Q2[i]/tcut)+sqrt(1.-t0/tcut))
        GEdip[i]=float(values[1])
        dGEdip[i]=float(values[2])
        GMdip[i]=float(values[3])
        dGMdip[i]=float(values[4])
        GEGMdip[i]=float(values[5])
        dGEGMdip[i]=float(values[6])
        
        if (zdata[i]<0.5 and GEdip[i]<1e-3):
            print(i)
            

    return Q2, zdata, GEdip, dGEdip, GMdip, dGMdip, GEGMdip, dGEGMdip, Gdip
#######################
##Read GE/GD, GM/nuGD, and GE/GM from John's 2007 paper
Q2_data, z_data, GEdip_data, dGEdip_data, GMdip_data, dGMdip_data, GEGMdip_data,dGEGMdip_data, Gdip_data=loadGEGM(1000)
#}}}

# %% Notebook cell 14
# Load GE/GM World data
#####################{{{
def loadPolGEGM(Q2_max):
    Q2=[]
    z=[]
    R=[]
    dR_Err=[]
    idat=[]
    lines= open('./data/proton/World_Polarization.dat').readlines()
    for i in range(1, len(lines)):
        values=lines[i].split()
        try:#eliminates descriptions in 1st line of file
            Q2test=float(values[0])
        except:
            continue
        if Q2test>Q2_max:
            continue
        
        Q2.append(float(values[0]))
        QQ=float(values[0])
        zz = (sqrt(1.+QQ/tcut)-sqrt(1.-t0/tcut))/(sqrt(1.+QQ/tcut)+sqrt(1.-t0/tcut))
        z.append(zz)
        R.append(float(values[1]))
        dR_Err.append(sqrt((float(values[2]))**2+(float(values[3]))**2))
        idat.append(int(values[4]))
    return Q2,z, R, dR_Err, idat

Q2_pol, z_pol,GEGMrat_pol,dGEGMrat_pol, expID=loadPolGEGM(1000)

Q2_pol=np.array(Q2_pol, dtype=float)
z_pol=np.array(z_pol, dtype=float)
GEGMrat_pol=np.array(GEGMrat_pol, dtype=float)
dGEGMrat_pol=np.array(dGEGMrat_pol, dtype=float)
expID=np.array(expID, dtype=int)
#}}}

# %% Notebook cell 16
##load GEGM fakeHQ data
##########################{{{
def loadHQGEGM(Q2_max):
    fitlines = open('./plotdata/reference/GEpGMp_highQ2_constraints.dat', 'r').readlines()
    N = len(fitlines) - 1 
    
    # Initialize arrays to store the data
    Q2_HQ = np.zeros(N, dtype=float)
    GEp_rat_HQ = np.zeros(N, dtype=float)
    dGEp_rat_HQ = np.zeros(N, dtype=float)
    GMp_rat_HQ = np.zeros(N, dtype=float)
    dGMp_rat_HQ = np.zeros(N, dtype=float)
    GEGMp_HQ = np.zeros(N, dtype=float)
    dGEGMp_HQ = np.zeros(N, dtype=float)

    # Loop through each line in the file (skip header)
    for i in range(1, len(fitlines)):  # Start from the second line
        values = fitlines[i].split()  

        try:
            Q2_HQ[i-1] = float(values[0]) 
            GEp_rat_HQ[i-1] = float(values[1])  
            dGEp_rat_HQ[i-1] = float(values[2]) 
            GMp_rat_HQ[i-1] = float(values[3])  
            dGMp_rat_HQ[i-1] = float(values[4]) 
            GEGMp_HQ[i-1] = GEp_rat_HQ[i-1] / GMp_rat_HQ[i-1]
            dGEGMp_HQ[i-1] = abs(GEGMp_HQ[i-1]) * sqrt((dGEp_rat_HQ[i-1]/GEp_rat_HQ[i-1])**2+(dGMp_rat_HQ[i-1]/GMp_rat_HQ[i-1])**2)
        except:
            continue  

    # Return the loaded data
    return Q2_HQ, GEp_rat_HQ, dGEp_rat_HQ, GMp_rat_HQ, dGMp_rat_HQ, GEGMp_HQ, dGEGMp_HQ

Q2_HQ, GEp_rat_HQ, dGEp_rat_HQ, GMp_rat_HQ, dGMp_rat_HQ, GEGMp_HQ, dGEGMp_HQ = loadHQGEGM(1000)
print(Q2_HQ)
print(GEp_rat_HQ)
print(dGEp_rat_HQ)
print(GMp_rat_HQ)
print(dGMp_rat_HQ)
print(GEGMp_HQ)
print(dGEGMp_HQ)
##########################}}}

# %% Notebook cell 18
# Proton plots use measured world data only; no updated projection input.


# %% Notebook cell 22
## Plot GE/GD, GM/muGD and GE/GM##########{{{
#Plot Range{{{
ymin1 =-0.9
ymax1 = 1.1
# ymin1 =-5.
# ymax1 = 4.
#}}}

com1 = r'World data' #John's 2007 paper
com2 = r'2018 fit (PLB)'
# com2 = r'New World fit, $k_{\max}=12$'
# com3 = r'World + PRad fit (without calibration)'
com3 = r'World + PRad fit'
# com3 = r'New Prad fit, $k_{\max}=12$'
# com3 = r'New World fit, $k_{\max}=12$'
com4 = r'fakeHQ data'
com6 = r'2017 new fit(without cali)'

font_prop = font_manager.FontProperties( size=12)
font_prop1 = font_manager.FontProperties( size=18)

f1, axes = plt.subplots(nrows=1, ncols=1, figsize=(8,7))
f1.subplots_adjust(bottom=0.08, top=0.96, hspace=0.1)

#########
axes.errorbar(Q2_data, GEdip_data, yerr=dGEdip_data,color='m', fmt='o', markersize=4, markeredgewidth=0.5, markeredgecolor='black', capsize=1.5, capthick=0.5, elinewidth=0.5, label=com1) # World data - purple points
# axes.errorbar(Q2_HQ, GEp_rat_HQ, yerr=dGEp_rat_HQ,color='g', fmt='o', markersize=4, markeredgewidth=0.5, markeredgecolor='black', capsize=1.5, capthick=0.5, elinewidth=0.5, label=com4)


# add 2018 fit (PLB) results{{{
axes.plot(Q2, GE_fit_rat, 'k-', linewidth=2, label=com2) #fitting line - black solid line
#axes.fill_between(Q2, GE_fit_rat-dGEGD, GE_fit_rat+dGEGD, edgecolor='r',facecolor='r',alpha=0.4)
axes.plot(Q2, GE_fit_rat+dGEGD, 'k--', linewidth=0.5) #fitting pos line - black dashed line
axes.plot(Q2, GE_fit_rat-dGEGD, 'k--', linewidth=0.5) #fitting neg line - black dashed line
axes.fill_between(Q2, GE_neg_rat, GE_pos_rat, edgecolor='gray',facecolor='gray',alpha=0.4) #red shading between neg and pos lines
#}}} 

# # #add world fitting results without corrections{{{
# axes.plot(Q2_new, GE_fit_rat_new, 'r-', linewidth=2, label=com6)  # red line
# axes.plot(Q2_new, GE_fit_rat_new+GE_err_rat_new, 'k--', linewidth=0.5)
# axes.plot(Q2_new, GE_fit_rat_new-GE_err_rat_new, 'k--', linewidth=0.5)
# axes.fill_between(Q2_new, GE_neg_rat_new, GE_pos_rat_new, edgecolor='gray',facecolor='gray',alpha=0.4)    
# # #}}}


# # add World + PRad fit results (without calibration){{{
# axes.plot(Q2_updated, GE_fit_rat_updated, 'r-', linewidth=2, label=com3)  # red line
# axes.plot(Q2_updated, GE_fit_rat_updated+GE_err_rat_updated, 'r--', linewidth=0.5)
# axes.plot(Q2_updated, GE_fit_rat_updated-GE_err_rat_updated, 'r--', linewidth=0.5)
# axes.fill_between(Q2_updated, GE_neg_rat_updated, GE_pos_rat_updated, edgecolor='r',facecolor='r',alpha=0.3)    
# #}}}

# add World + PRad fit results (with calibration){{{
axes.plot(Q2_updated, GE_fit_rat_updated_cali, 'r-', linewidth=2, label=com3)  # red line
axes.plot(Q2_updated, GE_fit_rat_updated_cali+dGEGD_updated_cali, 'r--', linewidth=0.5)
axes.plot(Q2_updated, GE_fit_rat_updated_cali-dGEGD_updated_cali, 'r--', linewidth=0.5)
axes.fill_between(Q2_updated, GE_neg_rat_updated_cali, GE_pos_rat_updated_cali, edgecolor='r',facecolor='r',alpha=0.3)    
#}}}

axes.set_xlim(Q2_min,100.)
#axes.set_xlim(Q2_min,Q2_max)
axes.set_ylim(ymin1,ymax1)
#axes.set_ylim(-1.2,1.2)
#axes.set_ylim(0.,1.05)

axes.set_xscale('log')
axes.set_ylabel('$G_E^p/G_{D}$', fontsize=24) # label, y-axis
axes.yaxis.set_label_coords(-0.17,0.5)
axes.set_xlabel('$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24) # label, x-axis

axes.xaxis.set_tick_params(width=1,length=7)
axes.yaxis.set_tick_params(width=1,length=7)
plt.tick_params(labelsize=18)
axes.legend(loc='best', fontsize=18, frameon=False)
save_notebook_figure(f1, 'Proton_GEGD')

#}}}

# %% Notebook cell 25
## Plot GE/GD, GM/muGD and GE/GM##########{{{
#Plot Range{{{
# ymin1 =-4.
# ymax1 = 5.
ymin1 =0.45
ymax1 = 1.15 
Q2plot1=100
#}}}

com1 = r'World data' #John's 2007 paper
com2 = r'2018 fit (PLB)'
# com2 = r'New World fit, $k_{\max}=12$'
# com3 = r'World + PRad fit (without calibration)'
com3 = r'World + PRad fit'
# com3 = r'New Prad fit, $k_{\max}=12$'
# com3 = r'New World fit, $k_{\max}=12$'
com4 = r'fakeHQ data'

font_prop = font_manager.FontProperties( size=12)
font_prop1 = font_manager.FontProperties( size=18)

f1, axes = plt.subplots(nrows=1, ncols=1, figsize=(8,7))
f1.subplots_adjust(bottom=0.08, top=0.96, hspace=0.1)

#########
axes.errorbar(Q2_data, GMdip_data, yerr=dGMdip_data,color='m', fmt='o', markersize=4, markeredgewidth=0.5, markeredgecolor='black', capsize=1.5, capthick=0.5, elinewidth=0.5, label=com1) #world
# axes.errorbar(Q2_HQ, GMp_rat_HQ, yerr=dGMp_rat_HQ,color='g', fmt='o', markersize=4, markeredgewidth=0.5, markeredgecolor='black', capsize=1.5, capthick=0.5, elinewidth=0.5, label=com4)

# 2018 fit (PLB){{{
axes.plot(Q2, GM_fit_rat, 'k-', linewidth=2, label=com2)
#axes.fill_between(Q2, GM_fit_rat-dGMGD, GM_fit_rat+dGMGD, edgecolor='r',facecolor='r',alpha=0.4)
axes.plot(Q2, GM_fit_rat-dGMGD, 'k--', linewidth=0.5)
axes.plot(Q2, GM_fit_rat+dGMGD, 'k--', linewidth=0.5)
axes.fill_between(Q2, GM_neg_rat, GM_pos_rat, edgecolor='gray',facecolor='gray',alpha=0.4)
#}}}

# #New world Fit without corrections{{{
# axes.plot(Q2_new, GM_fit_rat_new, 'k-', linewidth=2, label=com2)
# #axes.fill_between(Q2, GM_fit_rat-dGMGD, GM_fit_rat+dGMGD, edgecolor='r',facecolor='r',alpha=0.4)
# axes.plot(Q2_new, GM_fit_rat_new-GM_err_rat_new, 'k--', linewidth=0.5)
# axes.plot(Q2_new, GM_fit_rat_new+GM_err_rat_new, 'k--', linewidth=0.5)
# axes.fill_between(Q2_new, GM_neg_rat_new, GM_pos_rat_new, edgecolor='gray',facecolor='gray',alpha=0.4)
# #}}}

# # World + PRad fit (without calibration){{{
# axes.plot(Q2_updated, GM_fit_rat_updated, 'r-', linewidth=2, label=com3)
# #axes.fill_between(Q2, GM_fit_rat-dGMGD, GM_fit_rat+dGMGD, edgecolor='r',facecolor='r',alpha=0.4)
# axes.plot(Q2_updated, GM_fit_rat_updated-GM_err_rat_updated, 'r--', linewidth=0.5)
# axes.plot(Q2_updated, GM_fit_rat_updated+GM_err_rat_updated, 'r--', linewidth=0.5)
# axes.fill_between(Q2_updated, GM_neg_rat_updated, GM_pos_rat_updated, edgecolor='r',facecolor='r',alpha=0.3)
# #}}}

# World + PRad fit (with calibration){{{
axes.plot(Q2_updated, GM_fit_rat_updated_cali, 'r-', linewidth=2, label=com3)
#axes.fill_between(Q2, GM_fit_rat-dGMGD, GM_fit_rat+dGMGD, edgecolor='r',facecolor='r',alpha=0.4)
axes.plot(Q2_updated, GM_fit_rat_updated_cali-dGMGD_updated_cali, 'r--', linewidth=0.5)
axes.plot(Q2_updated, GM_fit_rat_updated_cali+dGMGD_updated_cali, 'r--', linewidth=0.5)
axes.fill_between(Q2_updated, GM_neg_rat_updated_cali, GM_pos_rat_updated_cali, edgecolor='r',facecolor='r',alpha=0.3)
#}}}


axes.set_xlim(Q2_min,100)
#axes.set_xlim(Q2_min,Q2_max)
# axes.set_ylim(ymin1,ymax1)
axes.set_ylim(0.39,ymax1)
#axes.set_ylim(0.9,1.1)


axes.set_xscale('log')
axes.set_ylabel('$G_M^p/\mu_p G_{D}$', fontsize=24) # label, y-axis
axes.set_xlabel('$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24) # label, x-axis

axes.xaxis.set_tick_params(width=1,length=7)
axes.yaxis.set_tick_params(width=1,length=7)
plt.tick_params(labelsize=18)
axes.legend(loc='best', fontsize=18, frameon=False)
save_notebook_figure(f1, 'Proton_GMGD')
#}}}

# %% Notebook cell 28
## Plot GE/GD, GM/muGD and GE/GM##########{{{
#Plot Range{{{
# ymin1 =-10
# ymax1 = 10
ymin1 =-1.05
ymax1 = 1.22 
Q2plot1=100
#}}}

com1 = r'World data' #John's 2007 paper
com2 = r'2018 fit (PLB)'
# com2 = r'New World fit, $k_{\max}=12$'
# com3 = r'World + PRad fit (without calibration)'
com3 = r'World + PRad fit'
# com3 = r'New Prad fit, $k_{\max}=12$'
# com3 = r'New World fit, $k_{\max}=12$'
com4 = r'fakeHQ data'

font_prop = font_manager.FontProperties( size=12)
font_prop1 = font_manager.FontProperties( size=18)

f1, axes = plt.subplots(nrows=1, ncols=1, figsize=(8,6))
f1.subplots_adjust(bottom=0.08, top=0.96, hspace=0.1)

#########
# axes.errorbar(Q2_data, GEGMdip_data, yerr=dGEGMdip_data, fmt='o',color='black')
axes.errorbar(Q2_pol, GEGMrat_pol, yerr=dGEGMrat_pol, fmt='s', color='m', markersize=4, markeredgewidth=0.5, markeredgecolor='black', capsize=1.5, capthick=0.5, elinewidth=0.5, label=com1) #world
# axes.errorbar(Q2_HQ, GEGMp_HQ, yerr=dGEGMp_HQ, fmt='o', color='g', markersize=4, markeredgewidth=0.5, markeredgecolor='black', capsize=1.5, capthick=0.5, elinewidth=0.5, label=com4)


# 2018 fit (PLB){{{
axes.plot(Q2, GEGM_fit_rat, 'k-',linewidth=2,  label=com2)
#axes.fill_between(Q2, GEGM_fit_rat-dGEGM, GEGM_fit_rat+dGEGM, edgecolor='r',facecolor='r',alpha=0.4)
axes.plot(Q2, GEGM_fit_rat-abs(dGEGM), 'k--',linewidth=0.5)
axes.plot(Q2, GEGM_fit_rat+abs(dGEGM), 'k--',linewidth=0.5)
axes.fill_between(Q2, GEGM_neg_rat, GEGM_pos_rat, edgecolor='gray',facecolor='gray',alpha=0.4)
#}}}

# #New world Fit without corrections{{{
# axes.plot(Q2_new, GEGM_fit_rat_new, 'k-',linewidth=2,  label=com2)
# #axes.fill_between(Q2, GEGM_fit_rat-dGEGM, GEGM_fit_rat+dGEGM, edgecolor='r',facecolor='r',alpha=0.4)
# axes.plot(Q2_new, GEGM_fit_rat_new-GEGM_err_new, 'k--',linewidth=0.5)
# axes.plot(Q2_new, GEGM_fit_rat_new+GEGM_err_new, 'k--',linewidth=0.5)
# axes.fill_between(Q2_new, GEGM_neg_rat_new, GEGM_pos_rat_new, edgecolor='gray',facecolor='gray',alpha=0.4)
# #}}}

# # World + PRad fit (without calibration){{{
# axes.plot(Q2_updated, GEGM_fit_rat_updated, 'r-',linewidth=2,  label=com3)
# #axes.fill_between(Q2, GEGM_fit_rat-dGEGM, GEGM_fit_rat+dGEGM, edgecolor='r',facecolor='r',alpha=0.4)
# axes.plot(Q2_updated, GEGM_fit_rat_updated-GEGM_err_updated, 'r--',linewidth=0.5)
# axes.plot(Q2_updated, GEGM_fit_rat_updated+GEGM_err_updated, 'r--',linewidth=0.5)
# axes.fill_between(Q2_updated, GEGM_neg_rat_updated, GEGM_pos_rat_updated, edgecolor='r',facecolor='r',alpha=0.3)
# #}}}

# World + PRad fit (with calibration){{{
axes.plot(Q2_updated, GEGM_fit_rat_updated_cali, 'r-',linewidth=2,  label=com3)
#axes.fill_between(Q2, GEGM_fit_rat-dGEGM, GEGM_fit_rat+dGEGM, edgecolor='r',facecolor='r',alpha=0.4)
axes.plot(Q2_updated, GEGM_fit_rat_updated_cali-abs(dGEGM_updated_cali), 'r--',linewidth=0.5)
axes.plot(Q2_updated, GEGM_fit_rat_updated_cali+abs(dGEGM_updated_cali), 'r--',linewidth=0.5)
axes.fill_between(Q2_updated, GEGM_neg_rat_updated_cali, GEGM_pos_rat_updated_cali, edgecolor='r',facecolor='r',alpha=0.3)
#}}}

#axes.set_xlim(Q2_min,1000)
#axes.set_xlim(Q2_min,Q2_max)
# axes.set_ylim(ymin1,ymax1)
#axes.set_ylim(0.4,ymax1)
axes.set_xlim(Q2_min,15.)
axes.set_ylim(-0.3,1.1)

#axes.set_xscale('log')
axes.set_ylabel('$\mu_p G_E/G_M$', fontsize=24) # label, y-axis
axes.set_xlabel('$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24) # label, x-axis
#axes.xaxis.set_major_locator(MultipleLocator(Q2plot1/100))
#axes.xaxis.set_minor_locator(MultipleLocator(Q2plot1/200))

axes.xaxis.set_tick_params(width=1,length=7)
axes.yaxis.set_tick_params(width=1,length=7)
plt.tick_params(labelsize=18)
axes.legend(loc='best', fontsize=18, frameon=False)
save_notebook_figure(f1, 'Proton_GEGM')
#}}}

# %% Notebook cell 30
## Calculate proton F1 and F2 arrays ####################################{{{

# ----------------------------------------------------------------------
# Proton constants
# ----------------------------------------------------------------------
mu_p = GMp0
kappa_p = GMp0 - 1.0

# ----------------------------------------------------------------------
# Helper: tau_p
# ----------------------------------------------------------------------
def tau_p(Q2):
    return Q2 / (4.0 * Mass_p**2)

# ----------------------------------------------------------------------
# Helper: print three sample points from arrays
# ----------------------------------------------------------------------
def debug_print_samples(label, Q2_arr,
                        GE_ratio, dGE_ratio, GM_ratio, dGM_ratio,
                        gd, tau, GE, dGE, GM, dGM, F1, dF1, F2, dF2):
    """
    Print three representative points: first, middle, and last.
    """
    n = len(Q2_arr)
    if n == 0:
        print(f'[{label}] Empty array.')
        return

    sample_idx = sorted(set([0, n // 2, n - 1]))

    print('\n' + '=' * 90)
    print(f'[{label}] Debug summary')
    print(f'Length = {n}')
    print('-' * 90)
    print(' idx |      Q2 |       GD |      tau |   GE/GD |  dGE/GD |  GM/muGD | dGM/muGD'
          ' |       GE |      dGE |       GM |      dGM |       F1 |      dF1 |       F2 |      dF2')
    print('-' * 90)

    for i in sample_idx:
        print(f'{i:4d} | '
              f'{Q2_arr[i]:7.4f} | {gd[i]:8.4e} | {tau[i]:8.4e} | '
              f'{GE_ratio[i]:7.4f} | {dGE_ratio[i]:7.4f} | '
              f'{GM_ratio[i]:8.4f} | {dGM_ratio[i]:8.4f} | '
              f'{GE[i]:8.4e} | {dGE[i]:8.4e} | '
              f'{GM[i]:8.4e} | {dGM[i]:8.4e} | '
              f'{F1[i]:8.4e} | {dF1[i]:8.4e} | '
              f'{F2[i]:8.4e} | {dF2[i]:8.4e}')
    print('=' * 90)

# ----------------------------------------------------------------------
# Helper: convert ratio arrays to F1, F2 arrays
# Input:
#   GE_ratio    = GE^p / GD
#   dGE_ratio   = uncertainty of GE^p / GD
#   GM_ratio    = GM^p / (mu_p * GD)
#   dGM_ratio   = uncertainty of GM^p / (mu_p * GD)
# ----------------------------------------------------------------------
def calc_proton_F1F2(Q2_arr, GE_ratio, dGE_ratio, GM_ratio, dGM_ratio,
                     label='set', debug=False):

    # Convert to numpy arrays
    Q2_arr   = np.asarray(Q2_arr)
    GE_ratio = np.asarray(GE_ratio)
    dGE_ratio = np.asarray(dGE_ratio)
    GM_ratio = np.asarray(GM_ratio)
    dGM_ratio = np.asarray(dGM_ratio)

    # Basic shape check
    n = len(Q2_arr)
    if not (len(GE_ratio) == len(dGE_ratio) == len(GM_ratio) == len(dGM_ratio) == n):
        raise ValueError(
            f'[{label}] Array length mismatch: '
            f'len(Q2)={len(Q2_arr)}, len(GE_ratio)={len(GE_ratio)}, '
            f'len(dGE_ratio)={len(dGE_ratio)}, len(GM_ratio)={len(GM_ratio)}, '
            f'len(dGM_ratio)={len(dGM_ratio)}'
        )

    gd = GD(Q2_arr)
    tau = tau_p(Q2_arr)

    # Recover physical Sachs form factors
    GE = GE_ratio * gd
    dGE = dGE_ratio * gd

    GM = GM_ratio * mu_p * gd
    dGM = dGM_ratio * mu_p * gd

    # Dirac and Pauli form factors
    F1 = (GE + tau * GM) / (1.0 + tau)
    F2 = (GM - GE) / (kappa_p * (1.0 + tau))

    # Error propagation assuming GE and GM are uncorrelated
    dF1 = np.sqrt(dGE**2 + (tau * dGM)**2) / (1.0 + tau)
    dF2 = np.sqrt(dGE**2 + dGM**2) / (abs(kappa_p) * (1.0 + tau))

    if debug:
        debug_print_samples(label,
                            Q2_arr, GE_ratio, dGE_ratio, GM_ratio, dGM_ratio,
                            gd, tau, GE, dGE, GM, dGM, F1, dF1, F2, dF2)

    return F1, dF1, F2, dF2

# ----------------------------------------------------------------------
# 0) World data arrays
# ----------------------------------------------------------------------
F1p_data, dF1p_data, F2p_data, dF2p_data = calc_proton_F1F2(
    Q2_data,
    GEdip_data, dGEdip_data,
    GMdip_data, dGMdip_data,
    label='World data',
    debug=True
)

# ----------------------------------------------------------------------
# 1) 2018 fit (PLB) arrays
# ----------------------------------------------------------------------
F1p_fit, dF1p_fit, F2p_fit, dF2p_fit = calc_proton_F1F2(
    Q2,
    GE_fit_rat, dGEGD,
    GM_fit_rat, dGMGD,
    label='2018 fit (PLB)',
    debug=True
)

# ----------------------------------------------------------------------
# 2) World + PRad fit arrays
# ----------------------------------------------------------------------
F1p_updated, dF1p_updated, F2p_updated, dF2p_updated = calc_proton_F1F2(
    Q2_updated,
    GE_fit_rat_updated_cali, dGEGD_updated_cali,
    GM_fit_rat_updated_cali, dGMGD_updated_cali,
    label='World + PRad fit',
    debug=True
)

# ----------------------------------------------------------------------
# Keep unscaled copies for the standard F1/F2 plots.
# ----------------------------------------------------------------------
F1p_data_raw, dF1p_data_raw, F2p_data_raw, dF2p_data_raw = [
    np.array(arr, copy=True)
    for arr in (F1p_data, dF1p_data, F2p_data, dF2p_data)
]
F1p_fit_raw, dF1p_fit_raw, F2p_fit_raw, dF2p_fit_raw = [
    np.array(arr, copy=True)
    for arr in (F1p_fit, dF1p_fit, F2p_fit, dF2p_fit)
]
F1p_updated_raw, dF1p_updated_raw, F2p_updated_raw, dF2p_updated_raw = [
    np.array(arr, copy=True)
    for arr in (F1p_updated, dF1p_updated, F2p_updated, dF2p_updated)
]

# ----------------------------------------------------------------------
# Quantities used in the literature-style F1/F2 plots
# Q^4 F1, Q^6 F2, and Q^2 F2/F1 are obtained with Q2 = Q^2.
# The uncertainties are scaled by the same positive powers of Q2.
# ----------------------------------------------------------------------
def scale_F1F2_for_plot(Q2_arr, F1, dF1, F2, dF2):
    Q2_arr = np.asarray(Q2_arr, dtype=float)
    q4 = Q2_arr**2
    q6 = Q2_arr**3
    return (q4 * F1, q4 * np.abs(dF1),
            q6 * F2, q6 * np.abs(dF2))

# Subsequent proton F1/F2 cells plot the scaled quantities.
F1p_data, dF1p_data, F2p_data, dF2p_data = scale_F1F2_for_plot(
    Q2_data, F1p_data, dF1p_data, F2p_data, dF2p_data
)
F1p_fit, dF1p_fit, F2p_fit, dF2p_fit = scale_F1F2_for_plot(
    Q2, F1p_fit, dF1p_fit, F2p_fit, dF2p_fit
)
F1p_updated, dF1p_updated, F2p_updated, dF2p_updated = scale_F1F2_for_plot(
    Q2_updated, F1p_updated, dF1p_updated, F2p_updated, dF2p_updated
)
#}}}

# %% Notebook cell 31
## Plot proton $F_1^p$ and $F_2^p$ ################################################{{{

# ----------------------------------------------------------------------
# Plot settings
# ----------------------------------------------------------------------
com1 = r'World data'
com2 = r'2018 fit (PLB)'
com3 = r'World + PRad fit'

# Adjust ranges if needed
ymin_F1 = -0.10
ymax_F1 = 1.10

ymin_F2 = -0.10
ymax_F2 = 1.20

f1, axes = plt.subplots(nrows=3, ncols=2, figsize=(15, 18), sharex='col')
f1.subplots_adjust(left=0.09, right=0.98, bottom=0.07, top=0.97, hspace=0.12, wspace=0.22)

# ======================================================================
# Row 1, Col 1: F1^p, 2018 fit (PLB)
# ======================================================================
axes[0,0].errorbar(
    Q2_data, F1p_data_raw, yerr=dF1p_data_raw,
    color='m', fmt='o', markersize=4, markeredgewidth=0.5,
    markeredgecolor='black', capsize=1.5, capthick=0.5,
    elinewidth=0.5, label=com1
)

axes[0,0].plot(Q2, F1p_fit_raw, 'k-', linewidth=2, label=com2)
axes[0,0].plot(Q2, F1p_fit_raw + dF1p_fit_raw, 'k--', linewidth=0.5)
axes[0,0].plot(Q2, F1p_fit_raw - dF1p_fit_raw, 'k--', linewidth=0.5)
axes[0,0].fill_between(
    Q2, F1p_fit_raw - dF1p_fit_raw, F1p_fit_raw + dF1p_fit_raw,
    edgecolor='gray', facecolor='gray', alpha=0.4
)

axes[0,0].set_xscale('log')
axes[0,0].set_xlim(Q2_min, 100.0)
axes[0,0].set_ylim(ymin_F1, ymax_F1)
axes[0,0].set_ylabel(r'$F_1^p$', fontsize=24)
axes[0,0].text(0.97, 0.88, r'2018 fit (PLB)', transform=axes[0,0].transAxes, fontsize=18, ha='right', va='top')

axes[0,0].xaxis.set_tick_params(width=1, length=7)
axes[0,0].yaxis.set_tick_params(width=1, length=7)
axes[0,0].tick_params(labelsize=18)
axes[0,0].legend(loc='lower left', fontsize=16, frameon=False)

# ======================================================================
# Row 1, Col 2: F2^p, 2018 fit (PLB)
# ======================================================================
axes[0,1].errorbar(
    Q2_data, F2p_data_raw, yerr=dF2p_data_raw,
    color='m', fmt='o', markersize=4, markeredgewidth=0.5,
    markeredgecolor='black', capsize=1.5, capthick=0.5,
    elinewidth=0.5, label=com1
)

axes[0,1].plot(Q2, F2p_fit_raw, 'k-', linewidth=2, label=com2)
axes[0,1].plot(Q2, F2p_fit_raw + dF2p_fit_raw, 'k--', linewidth=0.5)
axes[0,1].plot(Q2, F2p_fit_raw - dF2p_fit_raw, 'k--', linewidth=0.5)
axes[0,1].fill_between(
    Q2, F2p_fit_raw - dF2p_fit_raw, F2p_fit_raw + dF2p_fit_raw,
    edgecolor='gray', facecolor='gray', alpha=0.4
)

axes[0,1].set_xscale('log')
axes[0,1].set_xlim(Q2_min, 100.0)
axes[0,1].set_ylim(ymin_F2, ymax_F2)
axes[0,1].set_ylabel(r'$F_2^p$', fontsize=24)
axes[0,1].text(0.97, 0.88, r'2018 fit (PLB)', transform=axes[0,1].transAxes, fontsize=18, ha='right', va='top')

axes[0,1].xaxis.set_tick_params(width=1, length=7)
axes[0,1].yaxis.set_tick_params(width=1, length=7)
axes[0,1].tick_params(labelsize=18)
axes[0,1].legend(loc='lower left', fontsize=16, frameon=False)

# ======================================================================
# Row 2, Col 1: F1^p, World + PRad fit
# ======================================================================
axes[1,0].errorbar(
    Q2_data, F1p_data_raw, yerr=dF1p_data_raw,
    color='m', fmt='o', markersize=4, markeredgewidth=0.5,
    markeredgecolor='black', capsize=1.5, capthick=0.5,
    elinewidth=0.5, label=com1
)

axes[1,0].plot(Q2_updated, F1p_updated_raw, 'r-', linewidth=2, label=com3)
axes[1,0].plot(Q2_updated, F1p_updated_raw + dF1p_updated_raw, 'r--', linewidth=0.5)
axes[1,0].plot(Q2_updated, F1p_updated_raw - dF1p_updated_raw, 'r--', linewidth=0.5)
axes[1,0].fill_between(
    Q2_updated, F1p_updated_raw - dF1p_updated_raw, F1p_updated_raw + dF1p_updated_raw,
    edgecolor='r', facecolor='r', alpha=0.3
)

axes[1,0].set_xscale('log')
axes[1,0].set_xlim(Q2_min, 100.0)
axes[1,0].set_ylim(ymin_F1, ymax_F1)
axes[1,0].set_ylabel(r'$F_1^p$', fontsize=24)
axes[1,0].text(0.97, 0.88, r'World + PRad fit', transform=axes[1,0].transAxes, fontsize=18, ha='right', va='top')

axes[1,0].xaxis.set_tick_params(width=1, length=7)
axes[1,0].yaxis.set_tick_params(width=1, length=7)
axes[1,0].tick_params(labelsize=18)
axes[1,0].legend(loc='lower left', fontsize=16, frameon=False)

# ======================================================================
# Row 2, Col 2: F2^p, World + PRad fit
# ======================================================================
axes[1,1].errorbar(
    Q2_data, F2p_data_raw, yerr=dF2p_data_raw,
    color='m', fmt='o', markersize=4, markeredgewidth=0.5,
    markeredgecolor='black', capsize=1.5, capthick=0.5,
    elinewidth=0.5, label=com1
)

axes[1,1].plot(Q2_updated, F2p_updated_raw, 'r-', linewidth=2, label=com3)
axes[1,1].plot(Q2_updated, F2p_updated_raw + dF2p_updated_raw, 'r--', linewidth=0.5)
axes[1,1].plot(Q2_updated, F2p_updated_raw - dF2p_updated_raw, 'r--', linewidth=0.5)
axes[1,1].fill_between(
    Q2_updated, F2p_updated_raw - dF2p_updated_raw, F2p_updated_raw + dF2p_updated_raw,
    edgecolor='r', facecolor='r', alpha=0.3
)

axes[1,1].set_xscale('log')
axes[1,1].set_xlim(Q2_min, 100.0)
axes[1,1].set_ylim(ymin_F2, ymax_F2)
axes[1,1].set_ylabel(r'$F_2^p$', fontsize=24)
axes[1,1].text(0.97, 0.88, r'World + PRad fit', transform=axes[1,1].transAxes, fontsize=18, ha='right', va='top')

axes[1,1].xaxis.set_tick_params(width=1, length=7)
axes[1,1].yaxis.set_tick_params(width=1, length=7)
axes[1,1].tick_params(labelsize=18)
axes[1,1].legend(loc='lower left', fontsize=16, frameon=False)

# ======================================================================
# Row 3, Col 1: F1^p, combined
# ======================================================================
axes[2,0].errorbar(
    Q2_data, F1p_data_raw, yerr=dF1p_data_raw,
    color='m', fmt='o', markersize=4, markeredgewidth=0.5,
    markeredgecolor='black', capsize=1.5, capthick=0.5,
    elinewidth=0.5, label=com1
)

axes[2,0].plot(Q2, F1p_fit_raw, 'k-', linewidth=2, label=com2)
axes[2,0].plot(Q2, F1p_fit_raw + dF1p_fit_raw, 'k--', linewidth=0.5)
axes[2,0].plot(Q2, F1p_fit_raw - dF1p_fit_raw, 'k--', linewidth=0.5)
axes[2,0].fill_between(
    Q2, F1p_fit_raw - dF1p_fit_raw, F1p_fit_raw + dF1p_fit_raw,
    edgecolor='gray', facecolor='gray', alpha=0.4
)

axes[2,0].plot(Q2_updated, F1p_updated_raw, 'r-', linewidth=2, label=com3)
axes[2,0].plot(Q2_updated, F1p_updated_raw + dF1p_updated_raw, 'r--', linewidth=0.5)
axes[2,0].plot(Q2_updated, F1p_updated_raw - dF1p_updated_raw, 'r--', linewidth=0.5)
axes[2,0].fill_between(
    Q2_updated, F1p_updated_raw - dF1p_updated_raw, F1p_updated_raw + dF1p_updated_raw,
    edgecolor='r', facecolor='r', alpha=0.3
)

axes[2,0].set_xscale('log')
axes[2,0].set_xlim(Q2_min, 100.0)
axes[2,0].set_ylim(ymin_F1, ymax_F1)
axes[2,0].set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)
axes[2,0].set_ylabel(r'$F_1^p$', fontsize=24)
axes[2,0].text(0.97, 0.88, r'Combined', transform=axes[2,0].transAxes, fontsize=18, ha='right', va='top')

axes[2,0].xaxis.set_tick_params(width=1, length=7)
axes[2,0].yaxis.set_tick_params(width=1, length=7)
axes[2,0].tick_params(labelsize=18)
axes[2,0].legend(loc='lower left', fontsize=16, frameon=False)

# ======================================================================
# Row 3, Col 2: F2^p, combined
# ======================================================================
axes[2,1].errorbar(
    Q2_data, F2p_data_raw, yerr=dF2p_data_raw,
    color='m', fmt='o', markersize=4, markeredgewidth=0.5,
    markeredgecolor='black', capsize=1.5, capthick=0.5,
    elinewidth=0.5, label=com1
)

axes[2,1].plot(Q2, F2p_fit_raw, 'k-', linewidth=2, label=com2)
axes[2,1].plot(Q2, F2p_fit_raw + dF2p_fit_raw, 'k--', linewidth=0.5)
axes[2,1].plot(Q2, F2p_fit_raw - dF2p_fit_raw, 'k--', linewidth=0.5)
axes[2,1].fill_between(
    Q2, F2p_fit_raw - dF2p_fit_raw, F2p_fit_raw + dF2p_fit_raw,
    edgecolor='gray', facecolor='gray', alpha=0.4
)

axes[2,1].plot(Q2_updated, F2p_updated_raw, 'r-', linewidth=2, label=com3)
axes[2,1].plot(Q2_updated, F2p_updated_raw + dF2p_updated_raw, 'r--', linewidth=0.5)
axes[2,1].plot(Q2_updated, F2p_updated_raw - dF2p_updated_raw, 'r--', linewidth=0.5)
axes[2,1].fill_between(
    Q2_updated, F2p_updated_raw - dF2p_updated_raw, F2p_updated_raw + dF2p_updated_raw,
    edgecolor='r', facecolor='r', alpha=0.3
)

axes[2,1].set_xscale('log')
axes[2,1].set_xlim(Q2_min, 100.0)
axes[2,1].set_ylim(ymin_F2, ymax_F2)
axes[2,1].set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)
axes[2,1].set_ylabel(r'$F_2^p$', fontsize=24)
axes[2,1].text(0.97, 0.88, r'Combined', transform=axes[2,1].transAxes, fontsize=18, ha='right', va='top')

axes[2,1].xaxis.set_tick_params(width=1, length=7)
axes[2,1].yaxis.set_tick_params(width=1, length=7)
axes[2,1].tick_params(labelsize=18)
axes[2,1].legend(loc='lower left', fontsize=16, frameon=False)

save_notebook_figure(f1, 'Proton_F1F2_Unscaled_3x2')
#}}}

# %% Notebook cell 32
## Plot proton $Q^4F_1^p$ and $Q^6F_2^p$ ################################################{{{

# ----------------------------------------------------------------------
# Plot settings
# ----------------------------------------------------------------------
com1 = r'World data'
com2 = r'2018 fit (PLB)'
com3 = r'World + PRad fit'

# Adjust ranges if needed
ymin_F1 = -0.20
ymax_F1 = 1.30

ymin_F2 = -0.50
ymax_F2 = 3.50

f1, axes = plt.subplots(nrows=3, ncols=2, figsize=(15, 18), sharex='col')
f1.subplots_adjust(left=0.09, right=0.98, bottom=0.07, top=0.97, hspace=0.12, wspace=0.22)

# ======================================================================
# Row 1, Col 1: F1^p, 2018 fit (PLB)
# ======================================================================
axes[0,0].errorbar(
    Q2_data, F1p_data, yerr=dF1p_data,
    color='m', fmt='o', markersize=4, markeredgewidth=0.5,
    markeredgecolor='black', capsize=1.5, capthick=0.5,
    elinewidth=0.5, label=com1
)

axes[0,0].plot(Q2, F1p_fit, 'k-', linewidth=2, label=com2)
axes[0,0].plot(Q2, F1p_fit + dF1p_fit, 'k--', linewidth=0.5)
axes[0,0].plot(Q2, F1p_fit - dF1p_fit, 'k--', linewidth=0.5)
axes[0,0].fill_between(
    Q2, F1p_fit - dF1p_fit, F1p_fit + dF1p_fit,
    edgecolor='gray', facecolor='gray', alpha=0.4
)

axes[0,0].set_xscale('log')
axes[0,0].set_xlim(Q2_min, 100.0)
axes[0,0].set_ylim(ymin_F1, ymax_F1)
axes[0,0].set_ylabel(r'$Q^4 F_1^p$ $[\mathrm{GeV}^4]$', fontsize=24)
axes[0,0].text(0.97, 0.88, r'2018 fit (PLB)', transform=axes[0,0].transAxes, fontsize=18, ha='right', va='top')

axes[0,0].xaxis.set_tick_params(width=1, length=7)
axes[0,0].yaxis.set_tick_params(width=1, length=7)
axes[0,0].tick_params(labelsize=18)
axes[0,0].legend(loc='upper left', fontsize=16, frameon=False)

# ======================================================================
# Row 1, Col 2: F2^p, 2018 fit (PLB)
# ======================================================================
axes[0,1].errorbar(
    Q2_data, F2p_data, yerr=dF2p_data,
    color='m', fmt='o', markersize=4, markeredgewidth=0.5,
    markeredgecolor='black', capsize=1.5, capthick=0.5,
    elinewidth=0.5, label=com1
)

axes[0,1].plot(Q2, F2p_fit, 'k-', linewidth=2, label=com2)
axes[0,1].plot(Q2, F2p_fit + dF2p_fit, 'k--', linewidth=0.5)
axes[0,1].plot(Q2, F2p_fit - dF2p_fit, 'k--', linewidth=0.5)
axes[0,1].fill_between(
    Q2, F2p_fit - dF2p_fit, F2p_fit + dF2p_fit,
    edgecolor='gray', facecolor='gray', alpha=0.4
)

axes[0,1].set_xscale('log')
axes[0,1].set_xlim(Q2_min, 100.0)
axes[0,1].set_ylim(ymin_F2, ymax_F2)
axes[0,1].set_ylabel(r'$Q^6 F_2^p$ $[\mathrm{GeV}^6]$', fontsize=24)
axes[0,1].text(0.97, 0.88, r'2018 fit (PLB)', transform=axes[0,1].transAxes, fontsize=18, ha='right', va='top')

axes[0,1].xaxis.set_tick_params(width=1, length=7)
axes[0,1].yaxis.set_tick_params(width=1, length=7)
axes[0,1].tick_params(labelsize=18)
axes[0,1].legend(loc='upper left', fontsize=16, frameon=False)

# ======================================================================
# Row 2, Col 1: F1^p, World + PRad fit
# ======================================================================
axes[1,0].errorbar(
    Q2_data, F1p_data, yerr=dF1p_data,
    color='m', fmt='o', markersize=4, markeredgewidth=0.5,
    markeredgecolor='black', capsize=1.5, capthick=0.5,
    elinewidth=0.5, label=com1
)

axes[1,0].plot(Q2_updated, F1p_updated, 'r-', linewidth=2, label=com3)
axes[1,0].plot(Q2_updated, F1p_updated + dF1p_updated, 'r--', linewidth=0.5)
axes[1,0].plot(Q2_updated, F1p_updated - dF1p_updated, 'r--', linewidth=0.5)
axes[1,0].fill_between(
    Q2_updated, F1p_updated - dF1p_updated, F1p_updated + dF1p_updated,
    edgecolor='r', facecolor='r', alpha=0.3
)

axes[1,0].set_xscale('log')
axes[1,0].set_xlim(Q2_min, 100.0)
axes[1,0].set_ylim(ymin_F1, ymax_F1)
axes[1,0].set_ylabel(r'$Q^4 F_1^p$ $[\mathrm{GeV}^4]$', fontsize=24)
axes[1,0].text(0.97, 0.88, r'World + PRad fit', transform=axes[1,0].transAxes, fontsize=18, ha='right', va='top')

axes[1,0].xaxis.set_tick_params(width=1, length=7)
axes[1,0].yaxis.set_tick_params(width=1, length=7)
axes[1,0].tick_params(labelsize=18)
axes[1,0].legend(loc='upper left', fontsize=16, frameon=False)

# ======================================================================
# Row 2, Col 2: F2^p, World + PRad fit
# ======================================================================
axes[1,1].errorbar(
    Q2_data, F2p_data, yerr=dF2p_data,
    color='m', fmt='o', markersize=4, markeredgewidth=0.5,
    markeredgecolor='black', capsize=1.5, capthick=0.5,
    elinewidth=0.5, label=com1
)

axes[1,1].plot(Q2_updated, F2p_updated, 'r-', linewidth=2, label=com3)
axes[1,1].plot(Q2_updated, F2p_updated + dF2p_updated, 'r--', linewidth=0.5)
axes[1,1].plot(Q2_updated, F2p_updated - dF2p_updated, 'r--', linewidth=0.5)
axes[1,1].fill_between(
    Q2_updated, F2p_updated - dF2p_updated, F2p_updated + dF2p_updated,
    edgecolor='r', facecolor='r', alpha=0.3
)

axes[1,1].set_xscale('log')
axes[1,1].set_xlim(Q2_min, 100.0)
axes[1,1].set_ylim(ymin_F2, ymax_F2)
axes[1,1].set_ylabel(r'$Q^6 F_2^p$ $[\mathrm{GeV}^6]$', fontsize=24)
axes[1,1].text(0.97, 0.88, r'World + PRad fit', transform=axes[1,1].transAxes, fontsize=18, ha='right', va='top')

axes[1,1].xaxis.set_tick_params(width=1, length=7)
axes[1,1].yaxis.set_tick_params(width=1, length=7)
axes[1,1].tick_params(labelsize=18)
axes[1,1].legend(loc='upper left', fontsize=16, frameon=False)

# ======================================================================
# Row 3, Col 1: F1^p, combined
# ======================================================================
axes[2,0].errorbar(
    Q2_data, F1p_data, yerr=dF1p_data,
    color='m', fmt='o', markersize=4, markeredgewidth=0.5,
    markeredgecolor='black', capsize=1.5, capthick=0.5,
    elinewidth=0.5, label=com1
)

axes[2,0].plot(Q2, F1p_fit, 'k-', linewidth=2, label=com2)
axes[2,0].plot(Q2, F1p_fit + dF1p_fit, 'k--', linewidth=0.5)
axes[2,0].plot(Q2, F1p_fit - dF1p_fit, 'k--', linewidth=0.5)
axes[2,0].fill_between(
    Q2, F1p_fit - dF1p_fit, F1p_fit + dF1p_fit,
    edgecolor='gray', facecolor='gray', alpha=0.4
)

axes[2,0].plot(Q2_updated, F1p_updated, 'r-', linewidth=2, label=com3)
axes[2,0].plot(Q2_updated, F1p_updated + dF1p_updated, 'r--', linewidth=0.5)
axes[2,0].plot(Q2_updated, F1p_updated - dF1p_updated, 'r--', linewidth=0.5)
axes[2,0].fill_between(
    Q2_updated, F1p_updated - dF1p_updated, F1p_updated + dF1p_updated,
    edgecolor='r', facecolor='r', alpha=0.3
)

axes[2,0].set_xscale('log')
axes[2,0].set_xlim(Q2_min, 100.0)
axes[2,0].set_ylim(ymin_F1, ymax_F1)
axes[2,0].set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)
axes[2,0].set_ylabel(r'$Q^4 F_1^p$ $[\mathrm{GeV}^4]$', fontsize=24)
axes[2,0].text(0.97, 0.88, r'Combined', transform=axes[2,0].transAxes, fontsize=18, ha='right', va='top')

axes[2,0].xaxis.set_tick_params(width=1, length=7)
axes[2,0].yaxis.set_tick_params(width=1, length=7)
axes[2,0].tick_params(labelsize=18)
axes[2,0].legend(loc='upper left', fontsize=16, frameon=False)

# ======================================================================
# Row 3, Col 2: F2^p, combined
# ======================================================================
axes[2,1].errorbar(
    Q2_data, F2p_data, yerr=dF2p_data,
    color='m', fmt='o', markersize=4, markeredgewidth=0.5,
    markeredgecolor='black', capsize=1.5, capthick=0.5,
    elinewidth=0.5, label=com1
)

axes[2,1].plot(Q2, F2p_fit, 'k-', linewidth=2, label=com2)
axes[2,1].plot(Q2, F2p_fit + dF2p_fit, 'k--', linewidth=0.5)
axes[2,1].plot(Q2, F2p_fit - dF2p_fit, 'k--', linewidth=0.5)
axes[2,1].fill_between(
    Q2, F2p_fit - dF2p_fit, F2p_fit + dF2p_fit,
    edgecolor='gray', facecolor='gray', alpha=0.4
)

axes[2,1].plot(Q2_updated, F2p_updated, 'r-', linewidth=2, label=com3)
axes[2,1].plot(Q2_updated, F2p_updated + dF2p_updated, 'r--', linewidth=0.5)
axes[2,1].plot(Q2_updated, F2p_updated - dF2p_updated, 'r--', linewidth=0.5)
axes[2,1].fill_between(
    Q2_updated, F2p_updated - dF2p_updated, F2p_updated + dF2p_updated,
    edgecolor='r', facecolor='r', alpha=0.3
)

axes[2,1].set_xscale('log')
axes[2,1].set_xlim(Q2_min, 100.0)
axes[2,1].set_ylim(ymin_F2, ymax_F2)
axes[2,1].set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)
axes[2,1].set_ylabel(r'$Q^6 F_2^p$ $[\mathrm{GeV}^6]$', fontsize=24)
axes[2,1].text(0.97, 0.88, r'Combined', transform=axes[2,1].transAxes, fontsize=18, ha='right', va='top')

axes[2,1].xaxis.set_tick_params(width=1, length=7)
axes[2,1].yaxis.set_tick_params(width=1, length=7)
axes[2,1].tick_params(labelsize=18)
axes[2,1].legend(loc='upper left', fontsize=16, frameon=False)

save_notebook_figure(f1, 'Proton_F1F2_3x2')
#}}}

# %% Notebook cell 33
## Plot proton $F_2^p/F_1^p$ and $Q^2F_2^p/F_1^p$ comparisons ##################{{{


def calc_ratio_with_uncertainty(f1, df1, f2, df2):
    f1, df1, f2, df2 = [np.asarray(a, dtype=float) for a in (f1, df1, f2, df2)]
    ratio = np.divide(f2, f1, out=np.full_like(f1, np.nan), where=np.abs(f1)>0)
    variance = np.divide(df2**2, f1**2, out=np.full_like(f1, np.nan), where=np.abs(f1)>0)
    variance += np.divide((f2*df1)**2, f1**4, out=np.full_like(f1, np.nan), where=np.abs(f1)>0)
    return ratio, np.sqrt(variance)


def plot_proton_F2F1_comparison(data_arrays, fit_arrays, sbs_arrays,
                                ylabel, ylim, legend_loc, output_name):
    Q2_data_plot, F1_data_plot, dF1_data_plot, F2_data_plot, dF2_data_plot = data_arrays
    Q2_fit_plot, F1_fit_plot, dF1_fit_plot, F2_fit_plot, dF2_fit_plot = fit_arrays
    Q2_sbs_plot, F1_sbs_plot, dF1_sbs_plot, F2_sbs_plot, dF2_sbs_plot = sbs_arrays

    R_data, dR_data = calc_ratio_with_uncertainty(
        F1_data_plot, dF1_data_plot, F2_data_plot, dF2_data_plot
    )
    R_2019, dR_2019 = calc_ratio_with_uncertainty(
        F1_fit_plot, dF1_fit_plot, F2_fit_plot, dF2_fit_plot
    )
    R_updated, dR_updated = calc_ratio_with_uncertainty(
        F1_sbs_plot, dF1_sbs_plot, F2_sbs_plot, dF2_sbs_plot
    )

    figure, axis = plt.subplots(figsize=(10, 8))
    axis.errorbar(
        Q2_data_plot, R_data, yerr=dR_data,
        color='m', fmt='o', markersize=4, markeredgewidth=0.5,
        markeredgecolor='black', capsize=1.5, capthick=0.5,
        elinewidth=0.5, label='World data'
    )
    axis.plot(Q2_fit_plot, R_2019, 'k-', linewidth=2, label='2018 fit (PLB)')
    axis.plot(Q2_fit_plot, R_2019 + dR_2019, 'k--', linewidth=0.5)
    axis.plot(Q2_fit_plot, R_2019 - dR_2019, 'k--', linewidth=0.5)
    axis.fill_between(
        Q2_fit_plot, R_2019 - dR_2019, R_2019 + dR_2019,
        edgecolor='gray', facecolor='gray', alpha=0.4
    )
    axis.plot(Q2_sbs_plot, R_updated, 'r-', linewidth=2, label='World + PRad fit')
    axis.plot(Q2_sbs_plot, R_updated + dR_updated, 'r--', linewidth=0.5)
    axis.plot(Q2_sbs_plot, R_updated - dR_updated, 'r--', linewidth=0.5)
    axis.fill_between(
        Q2_sbs_plot, R_updated - dR_updated, R_updated + dR_updated,
        edgecolor='r', facecolor='r', alpha=0.3
    )
    axis.set_xscale('log')
    axis.set_xlim(Q2_min, 100.0)
    axis.set_ylim(*ylim)
    axis.set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)
    axis.set_ylabel(ylabel, fontsize=24)
    axis.tick_params(labelsize=18)
    axis.legend(loc=legend_loc, fontsize=14, frameon=False)
    figure.tight_layout()
    save_notebook_figure(figure, output_name)


plot_proton_F2F1_comparison(
    data_arrays=(Q2_data, F1p_data_raw, dF1p_data_raw, F2p_data_raw, dF2p_data_raw),
    fit_arrays=(Q2, F1p_fit_raw, dF1p_fit_raw, F2p_fit_raw, dF2p_fit_raw),
    sbs_arrays=(Q2_updated, F1p_updated_raw, dF1p_updated_raw, F2p_updated_raw, dF2p_updated_raw),
    ylabel=r'$F_2^p/F_1^p$',
    ylim=(-0.20, 1.25),
    legend_loc='upper right',
    output_name='Proton_F2F1_Unscaled_Comparison',
)

plot_proton_F2F1_comparison(
    data_arrays=(Q2_data, F1p_data, dF1p_data, F2p_data, dF2p_data),
    fit_arrays=(Q2, F1p_fit, dF1p_fit, F2p_fit, dF2p_fit),
    sbs_arrays=(Q2_updated, F1p_updated, dF1p_updated, F2p_updated, dF2p_updated),
    ylabel=r'$Q^2 F_2^p/F_1^p$ $[\mathrm{GeV}^2]$',
    ylim=(-0.20, 4.50),
    legend_loc='upper left',
    output_name='Proton_F2F1_Comparison',
)
#}}}


# %% Notebook cell 36
##Load Q2max=1000 Fitting results#{{{
#filename='neutron_baseline_seg5.dat'
filename='./plotdata/reference/neutron_lookup.dat'

if os.path.isfile(filename):
    print('file exist', filename)

fitlines = open(filename, 'r').readlines()

##Extract results from text file for non-sum rule fits.
N = 2000
Q2n = np.zeros(N, dtype=float)
#Zn = np.zeros(N, dtype=float)
GEn_fit = np.zeros(N, dtype=float)
GEn_pos = np.zeros(N, dtype=float)
GEn_neg = np.zeros(N, dtype=float)
GMn_fit = np.zeros(N, dtype=float)
GMn_pos = np.zeros(N, dtype=float)
GMn_neg = np.zeros(N, dtype=float)
GEn_fit_rat = np.zeros(N, dtype=float)
GEn_pos_rat = np.zeros(N, dtype=float)
GEn_neg_rat = np.zeros(N, dtype=float)
GMn_fit_rat = np.zeros(N, dtype=float)
GMn_pos_rat = np.zeros(N, dtype=float)
GMn_neg_rat = np.zeros(N, dtype=float)
GEGMn_fit_rat = np.zeros(N, dtype=float)
GEGMn_pos_rat = np.zeros(N, dtype=float)
GEGMn_neg_rat = np.zeros(N, dtype=float)
GEn_err_rat = np.zeros(N, dtype=float)
GMn_err_rat = np.zeros(N, dtype=float)
GEGMn_err = np.zeros(N, dtype=float)
GEDn = np.zeros(N, dtype=float)
GMDn = np.zeros(N, dtype=float)

dGEGDn = np.zeros(N, dtype=float)
dGMGDn = np.zeros(N, dtype=float)
dGEGMn = np.zeros(N, dtype=float)

for i in range(0,N):

    values = fitlines[i+1].split()
    #if float(values[0]) > Q2plot:
    #    break
           
    Q2n[i]=float(values[0])
#    Zn[i]=float(values[1])
    GEn_fit_rat[i]=float(values[1])
    GEn_err_rat[i] = abs(float(values[2]) ) #/ abs(float(values[2]))
    dGEGDn[i] = abs(float(values[3]) )
    GMn_fit_rat[i]=float(values[4])
    GMn_err_rat[i] = abs(float(values[5]) ) #/ abs(float(values[4]))
    dGMGDn[i] = abs(float(values[6]) )  
       
    #dGEGD[i] = dG_RH(Q2[i], Einf_GEp, c0_GEp5, c_GEp5, d_GEp5, L_GEp5 ) 
    #dGMGD[i] = dG_RH(Q2[i], Einf_GMp, c0_GMp5, c_GMp5, d_GMp5, L_GMp5 ) 
    #dGEGD[i] = dG_RH(Q2[i], Einf_GEp, c0_GEp, c_GEp, d_GEp, L_GEp ) 
    #dGMGD[i] = dG_RH(Q2[i], Einf_GMp, c0_GMp, c_GMp, d_GMp, L_GMp ) 
    
    GEn_pos_rat[i] = GEn_fit_rat[i] + dGEGDn[i]
    GEn_neg_rat[i] = GEn_fit_rat[i] - dGEGDn[i]
    
    GMn_pos_rat[i] = GMn_fit_rat[i] + dGMGDn[i]
    GMn_neg_rat[i] = GMn_fit_rat[i] - dGMGDn[i]
    
    GEDn[i] = GD(Q2n[i]) * GEn0
    GMDn[i] = GD(Q2n[i]) * GMn0
    
    GEn_fit[i]=GEn_fit_rat[i] * GEDn[i]
    GMn_fit[i]=GMn_fit_rat[i] * GMDn[i]
    GEn_pos[i] = GEn_fit[i] + dGEGDn[i]* GEDn[i]
    GEn_neg[i] = GEn_fit[i] - dGEGDn[i]* GEDn[i]  
    GMn_pos[i] = GMn_fit[i] + dGMGDn[i]* GMDn[i]
    GMn_neg[i] = GMn_fit[i] - dGMGDn[i]* GMDn[i]
   
    GEGMn_fit_rat[i] = GEn_fit_rat[i] / GMn_fit_rat[i]
    GEGMn_err[i] = GEGMn_fit_rat[i]* sqrt((GEn_err_rat[i]/GEn_fit_rat[i])**2 + (GMn_err_rat[i]/GMn_fit_rat[i])**2)    
    dGEGMn[i] = GEGMn_fit_rat[i] * sqrt( (dGEGDn[i]/GEn_fit_rat[i])**2 + (dGMGDn[i]/GMn_fit_rat[i])**2 )
    
    GEGMn_pos_rat[i] = GEGMn_fit_rat[i]+GEGMn_err[i]
    GEGMn_neg_rat[i] = GEGMn_fit_rat[i]-GEGMn_err[i]


tcut=0.0779191396
t0 = -0.7

# %% Notebook cell 38
##Load updated GEn (Q2max=1000) SumRules output#{{{
# filename='./plotdata/out_world_updated_sumrules_leastsq_Q21000_z10_gb5_t0fix7_GEn.dat'
filename='./plotdata/final/GEn_lookup.dat'

if os.path.isfile(filename):
    print('file exist', filename)

fitlines = open(filename, 'r').readlines()

##Extract results from text file (sumrules output).
##Data lines: line 3~2402 (1-based) => fitlines[2]~fitlines[2401] (0-based)
N = 2000

Q2_updated = np.zeros(N, dtype=float)
z_updated  = np.zeros(N, dtype=float)

GEn_updated  = np.zeros(N, dtype=float)
dGEn_updated = np.zeros(N, dtype=float)
GD_updated   = np.zeros(N, dtype=float)

GEn_rat_updated     = np.zeros(N, dtype=float)
GEn_err_rat_updated = np.zeros(N, dtype=float)
GEn_pos_rat_updated = np.zeros(N, dtype=float)
GEn_neg_rat_updated = np.zeros(N, dtype=float)

##Lookup ratios with direct fit uncertainties
GEn_fit_rat_updated_cali = np.zeros(N, dtype=float)
dGEGDn_updated_cali      = np.zeros(N, dtype=float)
GEn_pos_rat_updated_cali = np.zeros(N, dtype=float)
GEn_neg_rat_updated_cali = np.zeros(N, dtype=float)

##Import GetFF from current folder

##kID mapping (default): 1:GEp, 2:GMp, 3:GEn, 4:GMn
kID_GEn = 3

for i in range(0,N):

    values = fitlines[i+1].split()   # skip first 1 header lines
    # columns: Q2, z, GEn, dGEn, GD
    Q2_updated[i]   = float(values[0])
    z_updated[i]    = float(values[1])
    GEn_updated[i]  = float(values[2])
    dGEn_updated[i] = abs(float(values[3]))
    GD_updated[i]   = float(values[4])

    ##Ratio to dipole GD
    GEn_rat_updated[i]     = GEn_updated[i] / GD_updated[i]
    GEn_err_rat_updated[i] = dGEn_updated[i] / GD_updated[i]

    GEn_pos_rat_updated[i] = GEn_rat_updated[i] + GEn_err_rat_updated[i]
    GEn_neg_rat_updated[i] = GEn_rat_updated[i] - GEn_err_rat_updated[i]

    ##Central value from the final lookup; uncertainty comes directly from the fit covariance.
    GEn_fit_rat_updated_cali[i] = GEn_rat_updated[i]
    
    #dGEGDn
    dGEGDn_updated_cali[i] = GEn_err_rat_updated[i]

    GEn_pos_rat_updated_cali[i] = GEn_fit_rat_updated_cali[i] + dGEGDn_updated_cali[i]
    GEn_neg_rat_updated_cali[i] = GEn_fit_rat_updated_cali[i] - dGEGDn_updated_cali[i]
##}}}


# %% Notebook cell 40
##Load updated GMn (Q2max=1000) Lookup + Calibrated ratios#{{{
filename='./plotdata/final/GMn_lookup.dat'

if os.path.isfile(filename):
    print('file exist', filename)

fitlines = open(filename, 'r').readlines()

##Extract results from text file (3 columns): Q2, GMn_rat, GMn_err_rat
##Read from line 2 to line 2001 (1-based) => fitlines[1] ~ fitlines[2000] (0-based)
N = 2000

Q2_updated_GMn = np.zeros(N, dtype=float)

GMn_fit_rat_updated = np.zeros(N, dtype=float)
GMn_err_rat_updated = np.zeros(N, dtype=float)
GMn_pos_rat_updated = np.zeros(N, dtype=float)
GMn_neg_rat_updated = np.zeros(N, dtype=float)

##Since no GD in file: compute GD(Q2) manually and use mu_n to recover GMn
GD_updated_GMn  = np.zeros(N, dtype=float)
GMDn_updated    = np.zeros(N, dtype=float)   # GD * mu_n
GMn_fit_updated = np.zeros(N, dtype=float)
GMn_pos_updated = np.zeros(N, dtype=float)
GMn_neg_updated = np.zeros(N, dtype=float)

##Lookup ratios with direct fit uncertainties
GMn_fit_rat_updated_cali = np.zeros(N, dtype=float)
dGMGDn_updated_cali      = np.zeros(N, dtype=float)
GMn_pos_rat_updated_cali = np.zeros(N, dtype=float)
GMn_neg_rat_updated_cali = np.zeros(N, dtype=float)

GMn_fit_updated_cali = np.zeros(N, dtype=float)
GMn_pos_updated_cali = np.zeros(N, dtype=float)
GMn_neg_updated_cali = np.zeros(N, dtype=float)

##Constants for dipole and neutron magnetic moment mu_n
Lambda2 = 0.71
mu_n = -1.91304272

##Import GetFF from current folder

##kID mapping (default): 1:GEp, 2:GMp, 3:GEn, 4:GMn
kID_GMn = 4

for i in range(0,N):

    values = fitlines[i+1].strip().split(',')
    # columns: Q2, GMn_rat, GMn_err_rat
    Q2_updated_GMn[i]        = float(values[0])
    GMn_fit_rat_updated[i]   = float(values[1])
    GMn_err_rat_updated[i]   = abs(float(values[2]))

    GMn_pos_rat_updated[i] = GMn_fit_rat_updated[i] + GMn_err_rat_updated[i]
    GMn_neg_rat_updated[i] = GMn_fit_rat_updated[i] - GMn_err_rat_updated[i]

    ##Manual dipole GD(Q2) and GMn0=mu_n normalization
    GD_updated_GMn[i] = 1.0 / (1.0 + Q2_updated_GMn[i]/Lambda2)**2
    GMDn_updated[i]   = GD_updated_GMn[i] * mu_n

    ##Recover absolute GMn from ratio
    GMn_fit_updated[i] = GMn_fit_rat_updated[i] * GMDn_updated[i]
    GMn_pos_updated[i] = (GMn_fit_rat_updated[i] + GMn_err_rat_updated[i]) * GMDn_updated[i]
    GMn_neg_updated[i] = (GMn_fit_rat_updated[i] - GMn_err_rat_updated[i]) * GMDn_updated[i]

    ##Use the replaced lookup table directly (Tritium fit).
    GMn_fit_rat_updated_cali[i] = GMn_fit_rat_updated[i]
    dGMGDn_updated_cali[i] = GMn_err_rat_updated[i]
    dGMGDn_updated_cali[i] = abs(dGMGDn_updated_cali[i])

    GMn_pos_rat_updated_cali[i] = GMn_fit_rat_updated_cali[i] + dGMGDn_updated_cali[i]
    GMn_neg_rat_updated_cali[i] = GMn_fit_rat_updated_cali[i] - dGMGDn_updated_cali[i]

    ##Recover absolute GMn with direct fit uncertainties using the same GD*mu_n
    GMn_fit_updated_cali[i] = GMn_fit_rat_updated_cali[i] * GMDn_updated[i]
    GMn_pos_updated_cali[i] = (GMn_fit_rat_updated_cali[i] + dGMGDn_updated_cali[i]) * GMDn_updated[i]
    GMn_neg_updated_cali[i] = (GMn_fit_rat_updated_cali[i] - dGMGDn_updated_cali[i]) * GMDn_updated[i]
##}}}


# %% Notebook cell 42
## Load GEn Data
#########################{{{
def loadGEn(Q2_max, t0, tcut):
    Q2n=[]
    Zn=[]
    GEn=[]
    dGEn=[]
    GEn_rat=[]
    dGEn_rat=[]
        
    fitlines = open('./data/neutron/World_GEn.dat', 'r').readlines()
    #fitlines = open('../data/DOE13_gen.out', 'r').readlines()
    for i in range(len(fitlines)):
        values = fitlines[i].split()
        values = np.array(values, dtype=float)
        try:#eliminates descriptions in 1st line of file
            Q2test=values[0]
        except:
            continue

        if Q2test>Q2_max:
            continue

        Q2n.append(values[0])
        Gdip = 1./(1.+values[0]/0.71)**2
        GEn.append(values[1])
        dGEn.append(values[2])
        GEn_rat.append(values[1]/Gdip)
        dGEn_rat.append(values[2]/Gdip)

        Q2 = float(values[0])
        z = (sqrt(1+Q2/tcut) - sqrt(1-t0/tcut))/(sqrt(1+Q2/tcut) + sqrt(1-t0/tcut))
        Zn.append(z)

    return Q2n,Zn, GEn, dGEn,GEn_rat,dGEn_rat
#######################
##Read GE/GD, GM/nuGD, and GE/GM from John's 2007 paper
Q2e_data_sr, Ze_data_sr, GE_data_sr, dGE_data_sr,GErat_data_sr,dGErat_data_sr =loadGEn(Q2plot, -0.7, 0.0779191396)

Q2e_data_sr=np.array(Q2e_data_sr, dtype=float)
Ze_data_sr=np.array(Ze_data_sr, dtype=float)
GE_data_sr=np.array(GE_data_sr, dtype=float)
dGE_data_sr=np.array(dGE_data_sr, dtype=float)
GErat_data_sr=np.array(GErat_data_sr, dtype=float)
dGErat_data_sr=np.array(dGErat_data_sr, dtype=float)
#}}}

# %% Notebook cell 44
## Load GMn Data
#########################{{{
def loadGMn(Q2_max, t0, tcut):
    Q2n=[]
    Zn=[]
    GMn=[]
    dGMn=[]
    GMn_rat=[]
    dGMn_rat=[]
        
    fitlines = open('./data/neutron/World_GMn.dat', 'r').readlines()
    for i in range(len(fitlines)):
        values = fitlines[i].split()
        values = np.array(values, dtype=float)
        try:#eliminates descriptions in 1st line of file
            Q2test=float(values[0])
        except:
            continue

        if Q2test>Q2_max:
            continue
        Q2n.append(values[0])
        Gdip = 1./(1.+values[0]/0.71)**2
        GMn_rat.append(values[1])
        dGMn_rat.append(values[2])
        GMn.append(values[1]*GMn0*Gdip)
        dGMn.append(values[2]*abs(GMn0)*Gdip)
    
        Q2 = float(values[0])
        z = (sqrt(1+Q2/tcut) - sqrt(1-t0/tcut))/(sqrt(1+Q2/tcut) + sqrt(1-t0/tcut))
        Zn.append(z)
    
    return Q2n,Zn,GMn, dGMn, GMn_rat, dGMn_rat
#######################
Q2m_data_sr, Zm_data_sr, GM_data_sr, dGM_data_sr, GMrat_data_sr, dGMrat_data_sr=loadGMn(Q2plot, -0.7,  0.0779191396)

Q2m_data_sr=np.array(Q2m_data_sr, dtype=float)
Zm_data_sr=np.array(Zm_data_sr, dtype=float)
GM_data_sr=np.array(GM_data_sr, dtype=float)
dGM_data_sr=np.array(dGM_data_sr, dtype=float)
GMrat_data_sr=np.array(GMrat_data_sr, dtype=float)
dGMrat_data_sr=np.array(dGMrat_data_sr, dtype=float)
#for i in range(len(Q2m_data)):
#    print '---', Q2m_data[i], GM_data[i]
#}}}

# %% Notebook cell 46
# Measured Tritium GMn points, with the same total errors used in the fit.
Tritium_points = np.loadtxt('./plotdata/final/Tritium_GMn_points.dat')
Q2_Tritium = Tritium_points[:, 0]
GMGD_Tritium = Tritium_points[:, 1]
dGMGD_Tritium = Tritium_points[:, 2]
assert len(Q2_Tritium) == 10
print('Measured Tritium GMn points:', len(Q2_Tritium))


# %% Notebook cell 47
#GEn0 = 0.0
Q2_max2=20.

# %% Notebook cell 50
## GEn vs Q2
ymin1 =-0.03
ymax1 = 0.78 
Q2plot1=100

com1 = r'World data' #John's 2007 paper
com2 = r'2018 fit (PLB)'
com3 = r'World fit'
com4 = r'fakeHQ data'

font_prop = font_manager.FontProperties( size=12)
font_prop1 = font_manager.FontProperties( size=18)

f1, axes = plt.subplots(nrows=1, ncols=1, figsize=(8,7))
f1.subplots_adjust(bottom=0.08, top=0.96, hspace=0.1)

#########2017 world Fit{{{
axes.plot(Q2n, GEn_fit_rat, 'k-', linewidth=2,  label=com2)
axes.fill_between(Q2n, GEn_neg_rat, GEn_pos_rat, edgecolor='gray',facecolor='gray',alpha=0.4)
axes.plot(Q2n, GEn_fit_rat-dGEGDn, 'k--', linewidth=0.5)
axes.plot(Q2n, GEn_fit_rat+dGEGDn, 'k--', linewidth=0.5)
#}}}

#########world data point{{{
axes.errorbar(Q2e_data_sr, GErat_data_sr, yerr=dGErat_data_sr,fmt='s', color='m', markersize=4, markeredgewidth=0.5, markeredgecolor='black', capsize=1.5, capthick=0.5, elinewidth=0.5, label=com1)
#}}}

#########World fit{{{
axes.plot(Q2_updated, GEn_fit_rat_updated_cali, 'r-', linewidth=2,  label=com3)
axes.fill_between(Q2_updated, GEn_neg_rat_updated_cali, GEn_pos_rat_updated_cali, edgecolor='r',facecolor='r',alpha=0.3)
axes.plot(Q2_updated, GEn_fit_rat_updated_cali-dGEGDn_updated_cali, 'r--', linewidth=0.5)
axes.plot(Q2_updated, GEn_fit_rat_updated_cali+dGEGDn_updated_cali, 'r--', linewidth=0.5)
#}}}

#########Measured data points{{{
#}}}

#axes.set_xlim(Q2_min,1000.)
axes.set_xlim(Q2_min,Q2_max2)
axes.set_ylim(ymin1,ymax1)
axes.set_xscale('log')
axes.set_ylabel('$G_E^n/G_{D}$', fontsize=30) # label, y-axis
axes.set_xlabel('$Q^2$ $[\mathrm{GeV}^2]$', fontsize=30) # label, x-axis

axes.xaxis.set_tick_params(width=1,length=7)
axes.yaxis.set_tick_params(width=1,length=7)
plt.tick_params(labelsize=18)
axes.legend(loc='best', fontsize=18, frameon=False)
save_notebook_figure(f1, 'Neutron_GEGD_World')

# %% Notebook cell 53
## Plotting GMn

ymin1 = 0.17
ymax1 = 1.2
Q2plot1=100

com1 = r'World data' #John's 2007 paper
com2 = r'2018 fit (PLB)'
com3 = r'World + Tritium fit'
com4 = r'fakeHQ data'

font_prop = font_manager.FontProperties( size=12)
font_prop1 = font_manager.FontProperties( size=18)

f1, axes = plt.subplots(nrows=1, ncols=1, figsize=(8,7))
f1.subplots_adjust(bottom=0.08, top=0.96, hspace=0.1)

#########world data point{{{
axes.errorbar(Q2m_data_sr, GMrat_data_sr, yerr=dGMrat_data_sr,fmt='s', color='m', markersize=4, markeredgewidth=0.5, markeredgecolor='black', capsize=1.5, capthick=0.5, elinewidth=0.5, label=com1)
#}}}

#########2017 world Fit{{{
axes.plot(Q2n, GMn_fit_rat, 'k-', linewidth=2,  label=com2)
axes.fill_between(Q2n, GMn_neg_rat, GMn_pos_rat, edgecolor='gray',facecolor='gray',alpha=0.4)
axes.plot(Q2n, GMn_fit_rat-dGMGDn, 'k--', linewidth=0.5)
axes.plot(Q2n, GMn_fit_rat+dGMGDn, 'k--', linewidth=0.5)
#}}}

#########2018 + updated $G_M^n${{{
axes.plot(Q2_updated_GMn, GMn_fit_rat_updated_cali, 'r-', linewidth=2,  label=com3)
axes.fill_between(Q2_updated_GMn, GMn_neg_rat_updated_cali, GMn_pos_rat_updated_cali, edgecolor='r',facecolor='r',alpha=0.3)
axes.plot(Q2_updated_GMn, GMn_fit_rat_updated_cali-dGMGDn_updated_cali, 'r--', linewidth=0.5)
axes.plot(Q2_updated_GMn, GMn_fit_rat_updated_cali+dGMGDn_updated_cali, 'r--', linewidth=0.5)
#}}}

#########Measured data points{{{
axes.errorbar(Q2_Tritium, GMGD_Tritium, yerr=dGMGD_Tritium, color='b', fmt='o', markersize=4, markeredgewidth=0.5, markeredgecolor='black', capsize=2.0, capthick=0.5, elinewidth=0.5, label='Tritium data (total error)')
#}}}


#axes.set_xlim(Q2_min,1000.)
axes.set_xlim(Q2_min,Q2_max2)
axes.set_ylim(ymin1,ymax1)
axes.set_xscale('log')
axes.set_ylabel(r'$G_M^n/(\mu_n G_D)$', fontsize=30) # label, y-axis
axes.set_xlabel('$Q^2$ $[\mathrm{GeV}^2]$', fontsize=30) # label, x-axis

axes.xaxis.set_tick_params(width=1,length=7)
axes.yaxis.set_tick_params(width=1,length=7)
plt.tick_params(labelsize=18)
axes.legend(loc='best', fontsize=18, frameon=False)
save_notebook_figure(f1, 'Neutron_GMGD_Tritium')

# %% Notebook cell 55
## Calculate neutron F1 and F2 arrays ####################################{{{

# ----------------------------------------------------------------------
# Neutron constants
# ----------------------------------------------------------------------
mu_n = GMn0
kappa_n = GMn0


# ----------------------------------------------------------------------
# Helper: convert ratio arrays to F1, F2 arrays
# Input:
#   GE_ratio    = GE^n / GD
#   dGE_ratio   = uncertainty of GE^n / GD
#   GM_ratio    = GM^n / (mu_n * GD)
#   dGM_ratio   = uncertainty of GM^n / (mu_n * GD)
# ----------------------------------------------------------------------
def calc_neutron_F1F2(Q2_arr, GE_ratio, dGE_ratio, GM_ratio, dGM_ratio,
                      label='set', debug=False):

    # Convert to numpy arrays
    Q2_arr = np.asarray(Q2_arr)
    GE_ratio = np.asarray(GE_ratio)
    dGE_ratio = np.asarray(dGE_ratio)
    GM_ratio = np.asarray(GM_ratio)
    dGM_ratio = np.asarray(dGM_ratio)

    # Basic shape check
    n = len(Q2_arr)
    if not (len(GE_ratio) == len(dGE_ratio) == len(GM_ratio) == len(dGM_ratio) == n):
        raise ValueError(
            f'[{label}] Array length mismatch: '
            f'len(Q2)={len(Q2_arr)}, len(GE_ratio)={len(GE_ratio)}, '
            f'len(dGE_ratio)={len(dGE_ratio)}, len(GM_ratio)={len(GM_ratio)}, '
            f'len(dGM_ratio)={len(dGM_ratio)}'
        )

    gd = GD(Q2_arr)
    tau = Q2_arr / (4.0 * Mass_n**2)

    # Recover physical Sachs form factors
    GE = GE_ratio * gd
    dGE = np.abs(dGE_ratio * gd)

    GM = GM_ratio * mu_n * gd
    dGM = np.abs(dGM_ratio * mu_n * gd)

    # Dirac and Pauli form factors; normalize F2 by kappa_n as in the proton plot
    F1 = (GE + tau * GM) / (1.0 + tau)
    F2 = (GM - GE) / (kappa_n * (1.0 + tau))

    # Error propagation assuming GE and GM are uncorrelated
    dF1 = np.sqrt(dGE**2 + (tau * dGM)**2) / (1.0 + tau)
    dF2 = np.sqrt(dGE**2 + dGM**2) / (abs(kappa_n) * (1.0 + tau))

    if debug:
        debug_print_samples(
            label,
            Q2_arr, GE_ratio, dGE_ratio, GM_ratio, dGM_ratio,
            gd, tau, GE, dGE, GM, dGM, F1, dF1, F2, dF2
        )

    return F1, dF1, F2, dF2


# ----------------------------------------------------------------------
# 1) 2018 fit (PLB)
# ----------------------------------------------------------------------
F1n_fit, dF1n_fit, F2n_fit, dF2n_fit = calc_neutron_F1F2(
    Q2n,
    GEn_fit_rat, dGEGDn,
    GMn_fit_rat, dGMGDn,
    label='2018 fit (PLB)',
    debug=True
)


# ----------------------------------------------------------------------
# 2) 2018 + updated $G_M^n$: The intermediate comparison replaces only GMn
# ----------------------------------------------------------------------
F1n_updated_GMn, dF1n_updated_GMn, F2n_updated_GMn, dF2n_updated_GMn = calc_neutron_F1F2(
    Q2n,
    GEn_fit_rat, dGEGDn,
    GMn_fit_rat_updated_cali, dGMGDn_updated_cali,
    label='2018 + updated $G_M^n$',
    debug=True
)


# ----------------------------------------------------------------------
# 3) World + Tritium fit: The final neutron result uses the new GEn and GMn lookups
# ----------------------------------------------------------------------
F1n_updated_fit, dF1n_updated_fit, F2n_updated_fit, dF2n_updated_fit = calc_neutron_F1F2(
    Q2_updated,
    GEn_fit_rat_updated_cali, dGEGDn_updated_cali,
    GMn_fit_rat_updated_cali, dGMGDn_updated_cali,
    label='World + Tritium fit',
    debug=True
)

# ----------------------------------------------------------------------
# Keep unscaled copies for the standard neutron F1/F2 plots.
# ----------------------------------------------------------------------
F1n_fit_raw, dF1n_fit_raw, F2n_fit_raw, dF2n_fit_raw = [
    np.array(arr, copy=True)
    for arr in (F1n_fit, dF1n_fit, F2n_fit, dF2n_fit)
]
F1n_updated_GMn_raw, dF1n_updated_GMn_raw, F2n_updated_GMn_raw, dF2n_updated_GMn_raw = [
    np.array(arr, copy=True)
    for arr in (F1n_updated_GMn, dF1n_updated_GMn, F2n_updated_GMn, dF2n_updated_GMn)
]
F1n_updated_fit_raw, dF1n_updated_fit_raw, F2n_updated_fit_raw, dF2n_updated_fit_raw = [
    np.array(arr, copy=True)
    for arr in (F1n_updated_fit, dF1n_updated_fit, F2n_updated_fit, dF2n_updated_fit)
]

# ----------------------------------------------------------------------
# Scale the arrays used by the subsequent neutron F1/F2 and F2/F1 plots.
# ----------------------------------------------------------------------
F1n_fit, dF1n_fit, F2n_fit, dF2n_fit = scale_F1F2_for_plot(
    Q2n, F1n_fit, dF1n_fit, F2n_fit, dF2n_fit
)
F1n_updated_GMn, dF1n_updated_GMn, F2n_updated_GMn, dF2n_updated_GMn = scale_F1F2_for_plot(
    Q2n, F1n_updated_GMn, dF1n_updated_GMn, F2n_updated_GMn, dF2n_updated_GMn
)
F1n_updated_fit, dF1n_updated_fit, F2n_updated_fit, dF2n_updated_fit = scale_F1F2_for_plot(
    Q2_updated, F1n_updated_fit, dF1n_updated_fit, F2n_updated_fit, dF2n_updated_fit
)
#}}}

# %% Notebook cell 56
## Plot neutron $F_1^n$ and $F_2^n$: individual fits ##############################{{{

# ----------------------------------------------------------------------
# Plot settings
# ----------------------------------------------------------------------
com1 = r'2018 fit (PLB)'
com2 = r'2018 + updated $G_M^n$'
com3 = r'World + Tritium fit'

ymin_F1n = -0.05
ymax_F1n = 0.01

ymin_F2n = -0.05
ymax_F2n = 1.10

f1, axes = plt.subplots(nrows=3, ncols=2, figsize=(15, 18), sharex='col')
f1.subplots_adjust(left=0.09, right=0.98, bottom=0.07, top=0.97, hspace=0.12, wspace=0.22)


# ----------------------------------------------------------------------
# Helper: central line, uncertainty boundaries, and uncertainty band
# ----------------------------------------------------------------------
def plot_neutron_F1F2_band(axis, Q2_arr, values, errors,
                           color, label, alpha, band_color=None):
    if band_color is None:
        band_color = color

    axis.plot(Q2_arr, values, color=color, linewidth=2, label=label)
    axis.plot(Q2_arr, values + errors, color=color, linestyle='--', linewidth=0.5)
    axis.plot(Q2_arr, values - errors, color=color, linestyle='--', linewidth=0.5)
    axis.fill_between(
        Q2_arr, values - errors, values + errors,
        edgecolor=band_color, facecolor=band_color, alpha=alpha
    )


# ======================================================================
# Row 1: 2018 fit (PLB)
# ======================================================================
plot_neutron_F1F2_band(
    axes[0,0], Q2n, F1n_fit_raw, dF1n_fit_raw,
    color='k', label=com1, alpha=0.4, band_color='gray'
)
plot_neutron_F1F2_band(
    axes[0,1], Q2n, F2n_fit_raw, dF2n_fit_raw,
    color='k', label=com1, alpha=0.4, band_color='gray'
)
axes[0,0].text(0.06, 0.10, r'2018 fit (PLB)', transform=axes[0,0].transAxes, fontsize=18, ha='left', va='bottom')
axes[0,1].text(0.06, 0.10, r'2018 fit (PLB)', transform=axes[0,1].transAxes, fontsize=18, ha='left', va='bottom')


# ======================================================================
# Row 2: 2018 + updated $G_M^n$
# ======================================================================
plot_neutron_F1F2_band(
    axes[1,0], Q2n, F1n_updated_GMn_raw, dF1n_updated_GMn_raw,
    color='b', label=com2, alpha=0.3
)
plot_neutron_F1F2_band(
    axes[1,1], Q2n, F2n_updated_GMn_raw, dF2n_updated_GMn_raw,
    color='b', label=com2, alpha=0.3
)
axes[1,0].text(0.06, 0.10, r'2018 + updated $G_M^n$', transform=axes[1,0].transAxes, fontsize=18, ha='left', va='bottom')
axes[1,1].text(0.06, 0.10, r'2018 + updated $G_M^n$', transform=axes[1,1].transAxes, fontsize=18, ha='left', va='bottom')


# ======================================================================
# Row 3: World + Tritium fit
# ======================================================================
plot_neutron_F1F2_band(
    axes[2,0], Q2_updated, F1n_updated_fit_raw, dF1n_updated_fit_raw,
    color='r', label=com3, alpha=0.3
)
plot_neutron_F1F2_band(
    axes[2,1], Q2_updated, F2n_updated_fit_raw, dF2n_updated_fit_raw,
    color='r', label=com3, alpha=0.3
)
axes[2,0].text(0.06, 0.10, r'World + Tritium fit', transform=axes[2,0].transAxes, fontsize=18, ha='left', va='bottom')
axes[2,1].text(0.06, 0.10, r'World + Tritium fit', transform=axes[2,1].transAxes, fontsize=18, ha='left', va='bottom')


# ======================================================================
# Common axis formatting
# ======================================================================
for r in range(0, 3):
    for c in range(0, 2):
        axes[r,c].set_xlim(Q2_min, 100.0)
        axes[r,c].set_xscale('log')
        axes[r,c].xaxis.set_tick_params(width=1, length=7)
        axes[r,c].yaxis.set_tick_params(width=1, length=7)
        axes[r,c].tick_params(labelsize=18)
        legend_loc = 'lower right' if c == 0 else 'upper right'
        axes[r,c].legend(loc=legend_loc, fontsize=14, frameon=False)

    axes[r,0].set_ylim(ymin_F1n, ymax_F1n)
    axes[r,0].set_ylabel(r'$F_1^n$', fontsize=24)

    axes[r,1].set_ylim(ymin_F2n, ymax_F2n)
    axes[r,1].set_ylabel(r'$F_2^n$', fontsize=24)

axes[2,0].set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)
axes[2,1].set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)

save_notebook_figure(f1, 'Neutron_F1F2_Unscaled_3x2_Individual_World_Tritium')
#}}}

# %% Notebook cell 57
## Plot neutron $Q^4F_1^n$ and $Q^6F_2^n$: individual fits ##############################{{{

# ----------------------------------------------------------------------
# Plot settings
# ----------------------------------------------------------------------
com1 = r'2018 fit (PLB)'
com2 = r'2018 + updated $G_M^n$'
com3 = r'World + Tritium fit'

ymin_F1n = -2.50
ymax_F1n = 9.00

ymin_F2n = -18.00
ymax_F2n = 6.00

f1, axes = plt.subplots(nrows=3, ncols=2, figsize=(15, 18), sharex='col')
f1.subplots_adjust(left=0.09, right=0.98, bottom=0.07, top=0.97, hspace=0.12, wspace=0.22)


# ----------------------------------------------------------------------
# Helper: central line, uncertainty boundaries, and uncertainty band
# ----------------------------------------------------------------------
def plot_neutron_F1F2_band(axis, Q2_arr, values, errors,
                           color, label, alpha, band_color=None):
    if band_color is None:
        band_color = color

    axis.plot(Q2_arr, values, color=color, linewidth=2, label=label)
    axis.plot(Q2_arr, values + errors, color=color, linestyle='--', linewidth=0.5)
    axis.plot(Q2_arr, values - errors, color=color, linestyle='--', linewidth=0.5)
    axis.fill_between(
        Q2_arr, values - errors, values + errors,
        edgecolor=band_color, facecolor=band_color, alpha=alpha
    )


# ======================================================================
# Row 1: 2018 fit (PLB)
# ======================================================================
plot_neutron_F1F2_band(
    axes[0,0], Q2n, F1n_fit, dF1n_fit,
    color='k', label=com1, alpha=0.4, band_color='gray'
)
plot_neutron_F1F2_band(
    axes[0,1], Q2n, F2n_fit, dF2n_fit,
    color='k', label=com1, alpha=0.4, band_color='gray'
)
axes[0,0].text(0.97, 0.88, r'2018 fit (PLB)', transform=axes[0,0].transAxes, fontsize=18, ha='right', va='top')
axes[0,1].text(0.06, 0.10, r'2018 fit (PLB)', transform=axes[0,1].transAxes, fontsize=18, ha='left', va='bottom')


# ======================================================================
# Row 2: 2018 + updated $G_M^n$
# ======================================================================
plot_neutron_F1F2_band(
    axes[1,0], Q2n, F1n_updated_GMn, dF1n_updated_GMn,
    color='b', label=com2, alpha=0.3
)
plot_neutron_F1F2_band(
    axes[1,1], Q2n, F2n_updated_GMn, dF2n_updated_GMn,
    color='b', label=com2, alpha=0.3
)
axes[1,0].text(0.97, 0.88, r'2018 + updated $G_M^n$', transform=axes[1,0].transAxes, fontsize=18, ha='right', va='top')
axes[1,1].text(0.06, 0.10, r'2018 + updated $G_M^n$', transform=axes[1,1].transAxes, fontsize=18, ha='left', va='bottom')


# ======================================================================
# Row 3: World + Tritium fit
# ======================================================================
plot_neutron_F1F2_band(
    axes[2,0], Q2_updated, F1n_updated_fit, dF1n_updated_fit,
    color='r', label=com3, alpha=0.3
)
plot_neutron_F1F2_band(
    axes[2,1], Q2_updated, F2n_updated_fit, dF2n_updated_fit,
    color='r', label=com3, alpha=0.3
)
axes[2,0].text(0.97, 0.88, r'World + Tritium fit', transform=axes[2,0].transAxes, fontsize=18, ha='right', va='top')
axes[2,1].text(0.06, 0.10, r'World + Tritium fit', transform=axes[2,1].transAxes, fontsize=18, ha='left', va='bottom')


# ======================================================================
# Common axis formatting
# ======================================================================
for r in range(0, 3):
    for c in range(0, 2):
        axes[r,c].set_xlim(Q2_min, 100.0)
        axes[r,c].set_xscale('log')
        axes[r,c].xaxis.set_tick_params(width=1, length=7)
        axes[r,c].yaxis.set_tick_params(width=1, length=7)
        axes[r,c].tick_params(labelsize=18)
        legend_loc = 'upper left'
        axes[r,c].legend(loc=legend_loc, fontsize=14, frameon=False)

    axes[r,0].set_ylim(ymin_F1n, ymax_F1n)
    axes[r,0].set_ylabel(r'$Q^4 F_1^n$ $[\mathrm{GeV}^4]$', fontsize=24)

    axes[r,1].set_ylim(ymin_F2n, ymax_F2n)
    axes[r,1].set_ylabel(r'$Q^6 F_2^n$ $[\mathrm{GeV}^6]$', fontsize=24)

axes[2,0].set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)
axes[2,1].set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)

save_notebook_figure(f1, 'Neutron_F1F2_3x2_Individual_World_Tritium')
#}}}

# %% Notebook cell 58
## Plot neutron $F_1^n$ and $F_2^n$: fit comparisons ##############################{{{

# ----------------------------------------------------------------------
# Plot settings
# ----------------------------------------------------------------------
ymin_F1n = -0.05
ymax_F1n = 0.01

ymin_F2n = -0.05
ymax_F2n = 1.10

ymin_rel_F1n = 1.0e-3
ymax_rel_F1n = 2.0e3

ymin_rel_F2n = 1.0e-3
ymax_rel_F2n = 2.0e3

f2, axes_compare = plt.subplots(nrows=4, ncols=2, figsize=(15, 24), sharex='col')
f2.subplots_adjust(left=0.09, right=0.98, bottom=0.06, top=0.97, hspace=0.16, wspace=0.22)


# ----------------------------------------------------------------------
# Helper: relative uncertainty, with zero protection for small form factors
# ----------------------------------------------------------------------
def neutron_relative_uncertainty(values, errors, eps=1.0e-14):
    values = np.asarray(values)
    errors = np.asarray(errors)
    return np.divide(
        np.abs(errors), np.abs(values),
        out=np.full_like(values, np.nan, dtype=float),
        where=np.abs(values) > eps
    )


def plot_neutron_relative_uncertainty(axis, Q2_arr, values, errors, color, label):
    axis.plot(
        Q2_arr,
        neutron_relative_uncertainty(values, errors),
        color=color,
        linewidth=2,
        label=label,
    )


# ======================================================================
# Row 1: 2018 fit (PLB) vs 2018 + updated $G_M^n$
# ======================================================================
plot_neutron_F1F2_band(
    axes_compare[0,0], Q2n, F1n_fit_raw, dF1n_fit_raw,
    color='k', label=com1, alpha=0.20, band_color='gray'
)
plot_neutron_F1F2_band(
    axes_compare[0,0], Q2n, F1n_updated_GMn_raw, dF1n_updated_GMn_raw,
    color='b', label=com2, alpha=0.15
)

plot_neutron_F1F2_band(
    axes_compare[0,1], Q2n, F2n_fit_raw, dF2n_fit_raw,
    color='k', label=com1, alpha=0.20, band_color='gray'
)
plot_neutron_F1F2_band(
    axes_compare[0,1], Q2n, F2n_updated_GMn_raw, dF2n_updated_GMn_raw,
    color='b', label=com2, alpha=0.15
)
axes_compare[0,0].text(0.97, 0.5, '2018 fit (PLB)\nvs 2018 + updated $G_M^n$',                            transform=axes_compare[0,0].transAxes, fontsize=14, ha='right', va='top')
axes_compare[0,1].text(0.06, 0.08, '2018 fit (PLB)\nvs 2018 + updated $G_M^n$',                            transform=axes_compare[0,1].transAxes, fontsize=14, ha='left', va='bottom')


# ======================================================================
# Row 2: 2018 fit (PLB) vs World + Tritium fit
# ======================================================================
plot_neutron_F1F2_band(
    axes_compare[1,0], Q2n, F1n_fit_raw, dF1n_fit_raw,
    color='k', label=com1, alpha=0.20, band_color='gray'
)
plot_neutron_F1F2_band(
    axes_compare[1,0], Q2_updated, F1n_updated_fit_raw, dF1n_updated_fit_raw,
    color='r', label=com3, alpha=0.15
)

plot_neutron_F1F2_band(
    axes_compare[1,1], Q2n, F2n_fit_raw, dF2n_fit_raw,
    color='k', label=com1, alpha=0.20, band_color='gray'
)
plot_neutron_F1F2_band(
    axes_compare[1,1], Q2_updated, F2n_updated_fit_raw, dF2n_updated_fit_raw,
    color='r', label=com3, alpha=0.15
)
axes_compare[1,0].text(0.97, 0.5, '2018 fit (PLB)\nvs World + Tritium fit',                            transform=axes_compare[1,0].transAxes, fontsize=14, ha='right', va='top')
axes_compare[1,1].text(0.06, 0.08, '2018 fit (PLB)\nvs World + Tritium fit',                            transform=axes_compare[1,1].transAxes, fontsize=14, ha='left', va='bottom')


# ======================================================================
# Row 3: all three fits
# ======================================================================
plot_neutron_F1F2_band(
    axes_compare[2,0], Q2n, F1n_fit_raw, dF1n_fit_raw,
    color='k', label=com1, alpha=0.20, band_color='gray'
)
plot_neutron_F1F2_band(
    axes_compare[2,0], Q2n, F1n_updated_GMn_raw, dF1n_updated_GMn_raw,
    color='b', label=com2, alpha=0.15
)
plot_neutron_F1F2_band(
    axes_compare[2,0], Q2_updated, F1n_updated_fit_raw, dF1n_updated_fit_raw,
    color='r', label=com3, alpha=0.15
)

plot_neutron_F1F2_band(
    axes_compare[2,1], Q2n, F2n_fit_raw, dF2n_fit_raw,
    color='k', label=com1, alpha=0.20, band_color='gray'
)
plot_neutron_F1F2_band(
    axes_compare[2,1], Q2n, F2n_updated_GMn_raw, dF2n_updated_GMn_raw,
    color='b', label=com2, alpha=0.15
)
plot_neutron_F1F2_band(
    axes_compare[2,1], Q2_updated, F2n_updated_fit_raw, dF2n_updated_fit_raw,
    color='r', label=com3, alpha=0.15
)
axes_compare[2,0].text(0.97, 0.5, r'All Fits',                            transform=axes_compare[2,0].transAxes, fontsize=14, ha='right', va='top')
axes_compare[2,1].text(0.06, 0.08, r'All Fits',                            transform=axes_compare[2,1].transAxes, fontsize=14, ha='left', va='bottom')


# ======================================================================
# Row 4: relative uncertainties for all three fits
# ======================================================================
plot_neutron_relative_uncertainty(
    axes_compare[3,0], Q2n, F1n_fit_raw, dF1n_fit_raw,
    color='k', label=com1
)
plot_neutron_relative_uncertainty(
    axes_compare[3,0], Q2n, F1n_updated_GMn_raw, dF1n_updated_GMn_raw,
    color='b', label=com2
)
plot_neutron_relative_uncertainty(
    axes_compare[3,0], Q2_updated, F1n_updated_fit_raw, dF1n_updated_fit_raw,
    color='r', label=com3
)

plot_neutron_relative_uncertainty(
    axes_compare[3,1], Q2n, F2n_fit_raw, dF2n_fit_raw,
    color='k', label=com1
)
plot_neutron_relative_uncertainty(
    axes_compare[3,1], Q2n, F2n_updated_GMn_raw, dF2n_updated_GMn_raw,
    color='b', label=com2
)
plot_neutron_relative_uncertainty(
    axes_compare[3,1], Q2_updated, F2n_updated_fit_raw, dF2n_updated_fit_raw,
    color='r', label=com3
)
axes_compare[3,0].text(0.06, 0.88, r'Relative uncertainty',
                            transform=axes_compare[3,0].transAxes, fontsize=16)
axes_compare[3,1].text(0.06, 0.88, r'Relative uncertainty',
                            transform=axes_compare[3,1].transAxes, fontsize=16)


# ======================================================================
# Common axis formatting
# ======================================================================
for r in range(0, 4):
    for c in range(0, 2):
        axes_compare[r,c].set_xlim(Q2_min, 100.0)
        axes_compare[r,c].set_xscale('log')
        axes_compare[r,c].xaxis.set_tick_params(width=1, length=7)
        axes_compare[r,c].yaxis.set_tick_params(width=1, length=7)
        axes_compare[r,c].tick_params(labelsize=18)

        if r == 3:
            axes_compare[r,c].set_yscale('log')
            axes_compare[r,c].legend(loc='lower right', fontsize=12, frameon=False)
        else:
            legend_loc = 'lower right' if c == 0 else 'upper right'
            axes_compare[r,c].legend(loc=legend_loc, fontsize=14, frameon=False)

    if r < 3:
        axes_compare[r,0].set_ylim(ymin_F1n, ymax_F1n)
        axes_compare[r,0].set_ylabel(r'$F_1^n$', fontsize=24)

        axes_compare[r,1].set_ylim(ymin_F2n, ymax_F2n)
        axes_compare[r,1].set_ylabel(r'$F_2^n$', fontsize=24)
    else:
        axes_compare[r,0].set_ylim(ymin_rel_F1n, ymax_rel_F1n)
        axes_compare[r,0].set_ylabel(r'$\delta F_1^n/|F_1^n|$', fontsize=24)

        axes_compare[r,1].set_ylim(ymin_rel_F2n, ymax_rel_F2n)
        axes_compare[r,1].set_ylabel(r'$\delta F_2^n/|F_2^n|$', fontsize=24)

axes_compare[3,0].set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)
axes_compare[3,1].set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)

save_notebook_figure(f2, 'Neutron_F1F2_Unscaled_4x2_Comparisons_World_Tritium')
#}}}


# %% Notebook cell 59
## Plot neutron $Q^4F_1^n$ and $Q^6F_2^n$: fit comparisons ##############################{{{

# ----------------------------------------------------------------------
# Plot settings
# ----------------------------------------------------------------------
ymin_F1n = -2.50
ymax_F1n = 9.00

ymin_F2n = -18.00
ymax_F2n = 6.00

ymin_rel_F1n = 1.0e-3
ymax_rel_F1n = 2.0e3

ymin_rel_F2n = 1.0e-3
ymax_rel_F2n = 2.0e3

f2, axes_compare = plt.subplots(nrows=4, ncols=2, figsize=(15, 24), sharex='col')
f2.subplots_adjust(left=0.09, right=0.98, bottom=0.06, top=0.97, hspace=0.16, wspace=0.22)


# ----------------------------------------------------------------------
# Helper: relative uncertainty, with zero protection for small form factors
# ----------------------------------------------------------------------
def neutron_relative_uncertainty(values, errors, eps=1.0e-14):
    values = np.asarray(values)
    errors = np.asarray(errors)
    return np.divide(
        np.abs(errors), np.abs(values),
        out=np.full_like(values, np.nan, dtype=float),
        where=np.abs(values) > eps
    )


def plot_neutron_relative_uncertainty(axis, Q2_arr, values, errors, color, label):
    axis.plot(
        Q2_arr,
        neutron_relative_uncertainty(values, errors),
        color=color,
        linewidth=2,
        label=label,
    )


# ======================================================================
# Row 1: 2018 fit (PLB) vs 2018 + updated $G_M^n$
# ======================================================================
plot_neutron_F1F2_band(
    axes_compare[0,0], Q2n, F1n_fit, dF1n_fit,
    color='k', label=com1, alpha=0.20, band_color='gray'
)
plot_neutron_F1F2_band(
    axes_compare[0,0], Q2n, F1n_updated_GMn, dF1n_updated_GMn,
    color='b', label=com2, alpha=0.15
)

plot_neutron_F1F2_band(
    axes_compare[0,1], Q2n, F2n_fit, dF2n_fit,
    color='k', label=com1, alpha=0.20, band_color='gray'
)
plot_neutron_F1F2_band(
    axes_compare[0,1], Q2n, F2n_updated_GMn, dF2n_updated_GMn,
    color='b', label=com2, alpha=0.15
)
axes_compare[0,0].text(0.97, 0.88, '2018 fit (PLB)\nvs 2018 + updated $G_M^n$',                            transform=axes_compare[0,0].transAxes, fontsize=14, ha='right', va='top')
axes_compare[0,1].text(0.06, 0.08, '2018 fit (PLB)\nvs 2018 + updated $G_M^n$',                            transform=axes_compare[0,1].transAxes, fontsize=14, ha='left', va='bottom')


# ======================================================================
# Row 2: 2018 fit (PLB) vs World + Tritium fit
# ======================================================================
plot_neutron_F1F2_band(
    axes_compare[1,0], Q2n, F1n_fit, dF1n_fit,
    color='k', label=com1, alpha=0.20, band_color='gray'
)
plot_neutron_F1F2_band(
    axes_compare[1,0], Q2_updated, F1n_updated_fit, dF1n_updated_fit,
    color='r', label=com3, alpha=0.15
)

plot_neutron_F1F2_band(
    axes_compare[1,1], Q2n, F2n_fit, dF2n_fit,
    color='k', label=com1, alpha=0.20, band_color='gray'
)
plot_neutron_F1F2_band(
    axes_compare[1,1], Q2_updated, F2n_updated_fit, dF2n_updated_fit,
    color='r', label=com3, alpha=0.15
)
axes_compare[1,0].text(0.97, 0.88, '2018 fit (PLB)\nvs World + Tritium fit',                            transform=axes_compare[1,0].transAxes, fontsize=14, ha='right', va='top')
axes_compare[1,1].text(0.06, 0.08, '2018 fit (PLB)\nvs World + Tritium fit',                            transform=axes_compare[1,1].transAxes, fontsize=14, ha='left', va='bottom')


# ======================================================================
# Row 3: all three fits
# ======================================================================
plot_neutron_F1F2_band(
    axes_compare[2,0], Q2n, F1n_fit, dF1n_fit,
    color='k', label=com1, alpha=0.20, band_color='gray'
)
plot_neutron_F1F2_band(
    axes_compare[2,0], Q2n, F1n_updated_GMn, dF1n_updated_GMn,
    color='b', label=com2, alpha=0.15
)
plot_neutron_F1F2_band(
    axes_compare[2,0], Q2_updated, F1n_updated_fit, dF1n_updated_fit,
    color='r', label=com3, alpha=0.15
)

plot_neutron_F1F2_band(
    axes_compare[2,1], Q2n, F2n_fit, dF2n_fit,
    color='k', label=com1, alpha=0.20, band_color='gray'
)
plot_neutron_F1F2_band(
    axes_compare[2,1], Q2n, F2n_updated_GMn, dF2n_updated_GMn,
    color='b', label=com2, alpha=0.15
)
plot_neutron_F1F2_band(
    axes_compare[2,1], Q2_updated, F2n_updated_fit, dF2n_updated_fit,
    color='r', label=com3, alpha=0.15
)
axes_compare[2,0].text(0.97, 0.88, r'All Fits',                            transform=axes_compare[2,0].transAxes, fontsize=14, ha='right', va='top')
axes_compare[2,1].text(0.06, 0.08, r'All Fits',                            transform=axes_compare[2,1].transAxes, fontsize=14, ha='left', va='bottom')


# ======================================================================
# Row 4: relative uncertainties for all three fits
# ======================================================================
plot_neutron_relative_uncertainty(
    axes_compare[3,0], Q2n, F1n_fit, dF1n_fit,
    color='k', label=com1
)
plot_neutron_relative_uncertainty(
    axes_compare[3,0], Q2n, F1n_updated_GMn, dF1n_updated_GMn,
    color='b', label=com2
)
plot_neutron_relative_uncertainty(
    axes_compare[3,0], Q2_updated, F1n_updated_fit, dF1n_updated_fit,
    color='r', label=com3
)

plot_neutron_relative_uncertainty(
    axes_compare[3,1], Q2n, F2n_fit, dF2n_fit,
    color='k', label=com1
)
plot_neutron_relative_uncertainty(
    axes_compare[3,1], Q2n, F2n_updated_GMn, dF2n_updated_GMn,
    color='b', label=com2
)
plot_neutron_relative_uncertainty(
    axes_compare[3,1], Q2_updated, F2n_updated_fit, dF2n_updated_fit,
    color='r', label=com3
)
axes_compare[3,0].text(0.06, 0.88, r'Relative uncertainty',
                            transform=axes_compare[3,0].transAxes, fontsize=16)
axes_compare[3,1].text(0.06, 0.88, r'Relative uncertainty',
                            transform=axes_compare[3,1].transAxes, fontsize=16)


# ======================================================================
# Common axis formatting
# ======================================================================
for r in range(0, 4):
    for c in range(0, 2):
        axes_compare[r,c].set_xlim(Q2_min, 100.0)
        axes_compare[r,c].set_xscale('log')
        axes_compare[r,c].xaxis.set_tick_params(width=1, length=7)
        axes_compare[r,c].yaxis.set_tick_params(width=1, length=7)
        axes_compare[r,c].tick_params(labelsize=18)

        if r == 3:
            axes_compare[r,c].set_yscale('log')
            axes_compare[r,c].legend(loc='lower right', fontsize=12, frameon=False)
        else:
            legend_loc = 'upper left'
            axes_compare[r,c].legend(loc=legend_loc, fontsize=14, frameon=False)

    if r < 3:
        axes_compare[r,0].set_ylim(ymin_F1n, ymax_F1n)
        axes_compare[r,0].set_ylabel(r'$Q^4 F_1^n$ $[\mathrm{GeV}^4]$', fontsize=24)

        axes_compare[r,1].set_ylim(ymin_F2n, ymax_F2n)
        axes_compare[r,1].set_ylabel(r'$Q^6 F_2^n$ $[\mathrm{GeV}^6]$', fontsize=24)
    else:
        axes_compare[r,0].set_ylim(ymin_rel_F1n, ymax_rel_F1n)
        axes_compare[r,0].set_ylabel(r'$\delta(Q^4F_1^n)/|Q^4F_1^n|$', fontsize=24)

        axes_compare[r,1].set_ylim(ymin_rel_F2n, ymax_rel_F2n)
        axes_compare[r,1].set_ylabel(r'$\delta(Q^6F_2^n)/|Q^6F_2^n|$', fontsize=24)

axes_compare[3,0].set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)
axes_compare[3,1].set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)

save_notebook_figure(f2, 'Neutron_F1F2_4x2_Comparisons_World_Tritium')
#}}}


# %% Notebook cell 60
## Plot neutron $F_2^n/F_1^n$ and $Q^2F_2^n/F_1^n$ comparisons (2x3) ##################{{{


def plot_neutron_ratio_band(axis, x, ratio, dratio, color, label, alpha):
    denominators = {
        'k': (F1n_fit_raw, dF1n_fit_raw),
        'b': (F1n_updated_GMn_raw, dF1n_updated_GMn_raw),
        'r': (F1n_updated_fit_raw, dF1n_updated_fit_raw),
    }
    denominator, error = map(np.asarray, denominators[color])
    ratio = np.array(ratio, copy=True)
    dratio = np.array(dratio, copy=True)
    for j in np.flatnonzero(np.signbit(denominator[:-1]) != np.signbit(denominator[1:])):
        ratio[j:j+2] = np.nan
        dratio[j:j+2] = np.nan
    dratio[np.abs(denominator) <= np.abs(error)] = np.nan
    axis.plot(x, ratio, color + '-', linewidth=2, label=label)
    axis.plot(x, ratio + dratio, color + '--', linewidth=0.5)
    axis.plot(x, ratio - dratio, color + '--', linewidth=0.5)
    axis.fill_between(x, ratio - dratio, ratio + dratio,
                      edgecolor=color, facecolor=color, alpha=alpha)


def plot_neutron_ratio_grid(ratio_data, ylabel, ylim, legend_loc, output_name):
    figure, axes = plt.subplots(
        nrows=2, ncols=3, figsize=(21, 14), sharex='col', sharey=True
    )
    figure.subplots_adjust(
        left=0.06, right=0.99, bottom=0.08, top=0.93, hspace=0.24, wspace=0.18
    )

    # First row: individual fits.
    for column, (x, ratio, dratio, color, label) in enumerate(ratio_data):
        plot_neutron_ratio_band(
            axes[0, column], x, ratio, dratio, color, label, 0.30
        )
        axes[0, column].set_title(label, fontsize=16)

    # Second row: fit comparisons.
    ratio_groups = [
        ((0, 1), '2018 fit (PLB) vs 2018 + updated $G_M^n$'),
        ((0, 2), '2018 fit (PLB) vs World + Tritium fit'),
        ((0, 1, 2), 'All Fits'),
    ]
    for column, (indices, panel_title) in enumerate(ratio_groups):
        for index in indices:
            x, ratio, dratio, color, label = ratio_data[index]
            plot_neutron_ratio_band(
                axes[1, column], x, ratio, dratio, color, label, 0.15
            )
        axes[1, column].set_title(panel_title, fontsize=16)

    # Common axis formatting.
    for row in range(2):
        for column in range(3):
            axis = axes[row, column]
            axis.set_xscale('log')
            axis.set_xlim(Q2_min, 100)
            axis.set_ylim(*ylim)
            axis.tick_params(labelsize=18)
            axis.legend(loc=legend_loc, fontsize=12, frameon=False)

    for column in range(3):
        axes[1, column].set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=24)

    axes[0, 0].set_ylabel(ylabel, fontsize=24)
    axes[1, 0].set_ylabel(ylabel, fontsize=24)

    save_notebook_figure(figure, output_name)


R_n_2019_raw, dR_n_2019_raw = calc_ratio_with_uncertainty(
    F1n_fit_raw, dF1n_fit_raw, F2n_fit_raw, dF2n_fit_raw
)
R_n_updated_GMn_raw, dR_n_updated_GMn_raw = calc_ratio_with_uncertainty(
    F1n_updated_GMn_raw, dF1n_updated_GMn_raw, F2n_updated_GMn_raw, dF2n_updated_GMn_raw
)
R_n_updated_raw, dR_n_updated_raw = calc_ratio_with_uncertainty(
    F1n_updated_fit_raw, dF1n_updated_fit_raw, F2n_updated_fit_raw, dF2n_updated_fit_raw
)

ratio_data_raw = [
    (Q2n, R_n_2019_raw, dR_n_2019_raw, 'k', '2018 fit (PLB)'),
    (Q2n, R_n_updated_GMn_raw, dR_n_updated_GMn_raw, 'b', '2018 + updated $G_M^n$'),
    (Q2_updated, R_n_updated_raw, dR_n_updated_raw, 'r', 'World + Tritium fit'),
]

plot_neutron_ratio_grid(
    ratio_data=ratio_data_raw,
    ylabel=r'$F_2^n/F_1^n$',
    ylim=(-3000.0, 500.0),
    legend_loc='upper right',
    output_name='Neutron_F2F1_Unscaled_2x3_World_Tritium',
)

R_n_2019, dR_n_2019 = calc_ratio_with_uncertainty(
    F1n_fit, dF1n_fit, F2n_fit, dF2n_fit
)
R_n_updated_GMn, dR_n_updated_GMn = calc_ratio_with_uncertainty(
    F1n_updated_GMn, dF1n_updated_GMn, F2n_updated_GMn, dF2n_updated_GMn
)
R_n_updated, dR_n_updated = calc_ratio_with_uncertainty(
    F1n_updated_fit, dF1n_updated_fit, F2n_updated_fit, dF2n_updated_fit
)

ratio_data = [
    (Q2n, R_n_2019, dR_n_2019, 'k', '2018 fit (PLB)'),
    (Q2n, R_n_updated_GMn, dR_n_updated_GMn, 'b', '2018 + updated $G_M^n$'),
    (Q2_updated, R_n_updated, dR_n_updated, 'r', 'World + Tritium fit'),
]

plot_neutron_ratio_grid(
    ratio_data=ratio_data,
    ylabel=r'$Q^2 F_2^n/F_1^n$ $[\mathrm{GeV}^2]$',
    ylim=(-20.0, 20.0),
    legend_loc='upper left',
    output_name='Neutron_F2F1_2x3_World_Tritium',
)
#}}}


# %% Notebook cell 64
## Load Data
KAPPA_U = 1.67
KAPPA_D = -2.03

GEn0 = 0
GEu0 = (2.*GEp0 + GEn0)
GMu0 = (2.*GMp0 + GMn0)
GEd0 = (2.*GEn0 + GEp0)
GMd0 = (2.*GMn0 + GMp0)

F1p0 = GEp0
F2p0 = -(GEp0 - GMp0)
F1n0 = GEn0
F2n0 = -(GEn0 - GMn0)

F1u0 = (2.*F1p0 + F1n0)
F2u0 = (2.*F2p0 + F2n0)
F1d0 = (2.*F1n0 + F1p0)
F2d0 = (2.*F2n0 + F2p0)

N=len(Q2)
print("N = ", N)
GEu = np.zeros(N, dtype=float)
GEd = np.zeros(N, dtype=float)
GMu = np.zeros(N, dtype=float)
GMd = np.zeros(N, dtype=float)
dGEu = np.zeros(N, dtype=float)
dGEd = np.zeros(N, dtype=float)
dGMu = np.zeros(N, dtype=float)
dGMd = np.zeros(N, dtype=float)

GEu_rat = np.zeros(N, dtype=float)
GEd_rat = np.zeros(N, dtype=float)
GMu_rat = np.zeros(N, dtype=float)
GMd_rat = np.zeros(N, dtype=float)
dGEu_rat = np.zeros(N, dtype=float)
dGEd_rat = np.zeros(N, dtype=float)
dGMu_rat = np.zeros(N, dtype=float)
dGMd_rat = np.zeros(N, dtype=float)

GEGMu = np.zeros(N, dtype=float)
GEGMd = np.zeros(N, dtype=float)
dGEGMu = np.zeros(N, dtype=float)
dGEGMd = np.zeros(N, dtype=float)

F1p = np.zeros(N, dtype=float)
F2p = np.zeros(N, dtype=float)
dF1p = np.zeros(N, dtype=float)
dF2p = np.zeros(N, dtype=float)
F1n = np.zeros(N, dtype=float)
F2n = np.zeros(N, dtype=float)
dF1n = np.zeros(N, dtype=float)
dF2n = np.zeros(N, dtype=float)

F1u = np.zeros(N, dtype=float)
F1d = np.zeros(N, dtype=float)
F2u = np.zeros(N, dtype=float)
F2d = np.zeros(N, dtype=float)
dF1u = np.zeros(N, dtype=float)
dF1d = np.zeros(N, dtype=float)
dF2u = np.zeros(N, dtype=float)
dF2d = np.zeros(N, dtype=float)

F1u_rat = np.zeros(N, dtype=float)
F1d_rat = np.zeros(N, dtype=float)
F2u_rat = np.zeros(N, dtype=float)
F2d_rat = np.zeros(N, dtype=float)
dF1u_rat = np.zeros(N, dtype=float)
dF1d_rat = np.zeros(N, dtype=float)
dF2u_rat = np.zeros(N, dtype=float)
dF2d_rat = np.zeros(N, dtype=float)

F1F2u = np.zeros(N, dtype=float)
F1F2d = np.zeros(N, dtype=float)
dF1F2u = np.zeros(N, dtype=float)
dF1F2d = np.zeros(N, dtype=float)

F1uF1d = np.zeros(N, dtype=float)
F2uF2d = np.zeros(N, dtype=float)
dF1uF1d = np.zeros(N, dtype=float)
dF2uF2d = np.zeros(N, dtype=float)



# Legacy empty data-file output disabled.
for i in range(0,N):
    GEu[i] =  (2.*GE_fit[i] + GEn_fit[i])
    dGEu[i] = sqrt( (2.*(GE_pos[i]-GE_fit[i]))**2 
                            + (1.*(GEn_pos[i]-GEn_fit[i]))**2 )
   
    GEd[i] =  (2.*GEn_fit[i] + GE_fit[i]) 
    dGEd[i] = sqrt( (2.*(GEn_pos[i]-GEn_fit[i]))**2 
                            + (1.*(GE_pos[i]-GE_fit[i]))**2 )

    GMu[i] =  (2.*GM_fit[i] + GMn_fit[i])
    dGMu[i] = sqrt( (2.*(GM_pos[i]-GM_fit[i]))**2 
                            + (1.*(GMn_pos[i]-GMn_fit[i]))**2 )
  
    GMd[i] =  (2.*GMn_fit[i] + GM_fit[i])
    dGMd[i] = sqrt( (2.*(GMn_pos[i]-GMn_fit[i]))**2 
                            + (1.*(GM_pos[i]-GM_fit[i]))**2 )
   
    Gdip = 1./(1.+Q2[i]/0.71)**2
    GEu_rat[i] = GEu[i]/(GEu0*Gdip)
    dGEu_rat[i] = dGEu[i]/(GEu0*Gdip)
    GEd_rat[i] = GEd[i]/(GEd0*Gdip)
    dGEd_rat[i] = dGEd[i]/(GEd0*Gdip)
    
    GMu_rat[i] = GMu[i]/(GMu0*Gdip)
    dGMu_rat[i] = dGMu[i]/(GMu0*Gdip)
    GMd_rat[i] = GMd[i]/(GMd0*Gdip)
    dGMd_rat[i] = dGMd[i]/(GMd0*Gdip)
    
    GEGMu[i] = GEu[i]/GMu[i]
    dGEGMu[i] = GEGMu[i] * sqrt( (dGEu[i]/GEu[i])**2 + (dGMu[i]/GMu[i])**2)
    GEGMd[i] = GEd[i]/GMd[i]
    dGEGMd[i] = GEGMd[i] * sqrt( (dGEd[i]/GEd[i])**2 + (dGMd[i]/GMd[i])**2)
    
    F1p[i] = (GE_fit[i] + Q2[i]/4.0/(Mass_p**2) * GM_fit[i]) / (1.+Q2[i]/4.0/(Mass_p**2))
    F2p[i] = -(GE_fit[i] - GM_fit[i]) / (1.+Q2[i]/4.0/(Mass_p**2))
      
    dF1p[i] = sqrt(  (1.*(GE_pos[i]-GE_fit[i]))**2 
                            + (Q2[i]/4.0/(Mass_p**2)*(GM_pos[i]-GM_fit[i]))**2 )/ (1.+Q2[i]/4.0/(Mass_p**2))
    
    dF2p[i] = sqrt(  (1.*(GE_pos[i]-GE_fit[i]))**2 
                            + (1.*(GM_pos[i]-GM_fit[i]))**2 )/ (1.+Q2[i]/4.0/(Mass_p**2))
    
    F1n[i] = (GEn_fit[i] + Q2[i]/4.0/(Mass_n**2) * GMn_fit[i]) / (1.+Q2[i]/4.0/(Mass_n**2))
    F2n[i] = -(GEn_fit[i] - GMn_fit[i]) / (1.+Q2[i]/4.0/(Mass_n**2))
   
    dF1n[i] = sqrt(  (1.*(GEn_pos[i]-GEn_fit[i]))**2 
                            + (Q2[i]/4.0/(Mass_n**2)*(GMn_pos[i]-GMn_fit[i]))**2) / (1.+Q2[i]/4.0/(Mass_n**2))

    dF2n[i] = sqrt(  (1.*(GEn_pos[i]-GEn_fit[i]))**2 
                            + (1.*(GMn_pos[i]-GMn_fit[i]))**2) / (1.+Q2[i]/4.0/(Mass_n**2))    
       
    F1u[i] =  (2.*F1p[i] + F1n[i])
    F2u[i] =  (2.*F2p[i] + F2n[i])
    dF1u[i] = sqrt( (2.*dF1p[i])**2 + (1.*dF1n[i])**2   )
    dF2u[i] = sqrt( (2.*dF2p[i])**2 + (1.*dF2n[i])**2   )

    F1d[i] =  (2.*F1n[i] + F1p[i])
    F2d[i] =  (2.*F2n[i] + F2p[i])
    dF1d[i] = sqrt( (2.*dF1n[i])**2 + (1.*dF1p[i])**2   )
    dF2d[i] = sqrt( (2.*dF2n[i])**2 + (1.*dF2p[i])**2   )
  
    F1u_rat[i] = F1u[i] * Q2[i]**2
    dF1u_rat[i] = dF1u[i] * Q2[i]**2
    F1d_rat[i] = F1d[i] * Q2[i]**2
    dF1d_rat[i] = dF1d[i] * Q2[i]**2
    F2u_rat[i] = F2u[i]  * Q2[i]**2 /KAPPA_U
    dF2u_rat[i] = dF2u[i]  * Q2[i]**2 /KAPPA_U
    F2d_rat[i] = F2d[i]  * Q2[i]**2 /KAPPA_D
    dF2d_rat[i] = dF2d[i]  * Q2[i]**2 /KAPPA_D
    
    F1F2u[i] = F2u[i]/F1u[i]/KAPPA_U
    dF1F2u[i] = F1F2u[i] * sqrt( (dF1u[i]/F1u[i])**2 +(dF2u[i]/F2u[i])**2  )
    F1F2d[i] = F2d[i]/F1d[i]/KAPPA_D
    dF1F2d[i] = F1F2d[i] * sqrt( (dF1d[i]/F1d[i])**2 +(dF2d[i]/F2d[i])**2  )

    F1uF1d[i] = F1d[i]/F1u[i]
    dF1uF1d[i] = F1uF1d[i] * sqrt( (dF1u[i]/F1u[i])**2 +(dF1d[i]/F1d[i])**2  )
    F2uF2d[i] = F2d[i]/F2u[i]
    dF2uF2d[i] = F2uF2d[i] * sqrt( (dF2u[i]/F2u[i])**2 +(dF2d[i]/F2d[i])**2  )
    
#     F1u_rat[i] = F1u[i]/(F1u0*Gdip)
#     dF1u_rat[i] = dF1u[i]/(F1u0*Gdip)
#     F1d_rat[i] = F1d[i]/(F1d0*Gdip)
#     dF1d_rat[i] = dF1d[i]/(F1d0*Gdip)
    
#     F2u_rat[i] = F2u[i]/(F2u0*Gdip)
#     dF2u_rat[i] = dF2u[i]/(F2u0*Gdip)
#     F2d_rat[i] = F2d[i]/(F2d0*Gdip)
#     dF2d_rat[i] = dF2d[i]/(F2d0*Gdip)



# %% Notebook cell 66
# --- 2018 + updated $G_M^n$: replace GMn with the calibrated updated result ---

GEu_set2  = np.zeros(N, dtype=float)
GEd_set2  = np.zeros(N, dtype=float)
GMu_set2  = np.zeros(N, dtype=float)
GMd_set2  = np.zeros(N, dtype=float)
dGEu_set2 = np.zeros(N, dtype=float)
dGEd_set2 = np.zeros(N, dtype=float)
dGMu_set2 = np.zeros(N, dtype=float)
dGMd_set2 = np.zeros(N, dtype=float)

GEu_rat_set2  = np.zeros(N, dtype=float)
GEd_rat_set2  = np.zeros(N, dtype=float)
GMu_rat_set2  = np.zeros(N, dtype=float)
GMd_rat_set2  = np.zeros(N, dtype=float)
dGEu_rat_set2 = np.zeros(N, dtype=float)
dGEd_rat_set2 = np.zeros(N, dtype=float)
dGMu_rat_set2 = np.zeros(N, dtype=float)
dGMd_rat_set2 = np.zeros(N, dtype=float)

GEGMu_set2  = np.zeros(N, dtype=float)
GEGMd_set2  = np.zeros(N, dtype=float)
dGEGMu_set2 = np.zeros(N, dtype=float)
dGEGMd_set2 = np.zeros(N, dtype=float)

F1p_set2  = np.zeros(N, dtype=float)
F2p_set2  = np.zeros(N, dtype=float)
dF1p_set2 = np.zeros(N, dtype=float)
dF2p_set2 = np.zeros(N, dtype=float)
F1n_set2  = np.zeros(N, dtype=float)
F2n_set2  = np.zeros(N, dtype=float)
dF1n_set2 = np.zeros(N, dtype=float)
dF2n_set2 = np.zeros(N, dtype=float)

F1u_set2  = np.zeros(N, dtype=float)
F1d_set2  = np.zeros(N, dtype=float)
F2u_set2  = np.zeros(N, dtype=float)
F2d_set2  = np.zeros(N, dtype=float)
dF1u_set2 = np.zeros(N, dtype=float)
dF1d_set2 = np.zeros(N, dtype=float)
dF2u_set2 = np.zeros(N, dtype=float)
dF2d_set2 = np.zeros(N, dtype=float)

F1u_rat_set2  = np.zeros(N, dtype=float)
F1d_rat_set2  = np.zeros(N, dtype=float)
F2u_rat_set2  = np.zeros(N, dtype=float)
F2d_rat_set2  = np.zeros(N, dtype=float)
dF1u_rat_set2 = np.zeros(N, dtype=float)
dF1d_rat_set2 = np.zeros(N, dtype=float)
dF2u_rat_set2 = np.zeros(N, dtype=float)
dF2d_rat_set2 = np.zeros(N, dtype=float)

F1F2u_set2  = np.zeros(N, dtype=float)
F1F2d_set2  = np.zeros(N, dtype=float)
dF1F2u_set2 = np.zeros(N, dtype=float)
dF1F2d_set2 = np.zeros(N, dtype=float)

F1uF1d_set2  = np.zeros(N, dtype=float)
F2uF2d_set2  = np.zeros(N, dtype=float)
dF1uF1d_set2 = np.zeros(N, dtype=float)
dF2uF2d_set2 = np.zeros(N, dtype=float)

for i in range(0, N):

    # Uncertainties (upper envelope)
    dGEp = abs(GE_pos[i]  - GE_fit[i])
    dGMp = abs(GM_pos[i]  - GM_fit[i])
    dGEn = abs(GEn_pos[i] - GEn_fit[i])

    # Use calibrated GMn from updated
    GMn_fit_use = GMn_fit_updated_cali[i]
    dGMn_use = abs(GMn_pos_updated_cali[i] - GMn_fit_updated_cali[i])

    # Flavor separation (Sachs)
    GEu_set2[i]  = 2.*GE_fit[i] + GEn_fit[i]
    dGEu_set2[i] = sqrt((2.*dGEp)**2 + (1.*dGEn)**2)

    GEd_set2[i]  = 2.*GEn_fit[i] + GE_fit[i]
    dGEd_set2[i] = sqrt((2.*dGEn)**2 + (1.*dGEp)**2)

    GMu_set2[i]  = 2.*GM_fit[i] + GMn_fit_use
    dGMu_set2[i] = sqrt((2.*dGMp)**2 + (1.*dGMn_use)**2)

    GMd_set2[i]  = 2.*GMn_fit_use + GM_fit[i]
    dGMd_set2[i] = sqrt((2.*dGMn_use)**2 + (1.*dGMp)**2)

    Gdip = 1./(1.+Q2[i]/0.71)**2
    GEu_rat_set2[i]  = GEu_set2[i]/(GEu0*Gdip)
    dGEu_rat_set2[i] = dGEu_set2[i]/(GEu0*Gdip)
    GEd_rat_set2[i]  = GEd_set2[i]/(GEd0*Gdip)
    dGEd_rat_set2[i] = dGEd_set2[i]/(GEd0*Gdip)

    GMu_rat_set2[i]  = GMu_set2[i]/(GMu0*Gdip)
    dGMu_rat_set2[i] = dGMu_set2[i]/(GMu0*Gdip)
    GMd_rat_set2[i]  = GMd_set2[i]/(GMd0*Gdip)
    dGMd_rat_set2[i] = dGMd_set2[i]/(GMd0*Gdip)

    GEGMu_set2[i]  = GEu_set2[i]/GMu_set2[i]
    dGEGMu_set2[i] = GEGMu_set2[i] * sqrt((dGEu_set2[i]/GEu_set2[i])**2 + (dGMu_set2[i]/GMu_set2[i])**2)
    GEGMd_set2[i]  = GEd_set2[i]/GMd_set2[i]
    dGEGMd_set2[i] = GEGMd_set2[i] * sqrt((dGEd_set2[i]/GEd_set2[i])**2 + (dGMd_set2[i]/GMd_set2[i])**2)

    tau_p = Q2[i]/4.0/(Mass_p**2)
    F1p_set2[i] = (GE_fit[i] + tau_p*GM_fit[i])/(1.+tau_p)
    F2p_set2[i] = -(GE_fit[i] - GM_fit[i])/(1.+tau_p)
    dF1p_set2[i] = sqrt((dGEp)**2 + (tau_p*dGMp)**2)/(1.+tau_p)
    dF2p_set2[i] = sqrt((dGEp)**2 + (dGMp)**2)/(1.+tau_p)

    tau_n = Q2[i]/4.0/(Mass_n**2)
    F1n_set2[i] = (GEn_fit[i] + tau_n*GMn_fit_use)/(1.+tau_n)
    F2n_set2[i] = -(GEn_fit[i] - GMn_fit_use)/(1.+tau_n)
    dF1n_set2[i] = sqrt((dGEn)**2 + (tau_n*dGMn_use)**2)/(1.+tau_n)
    dF2n_set2[i] = sqrt((dGEn)**2 + (dGMn_use)**2)/(1.+tau_n)

    F1u_set2[i] = 2.*F1p_set2[i] + F1n_set2[i]
    F2u_set2[i] = 2.*F2p_set2[i] + F2n_set2[i]
    dF1u_set2[i] = sqrt((2.*dF1p_set2[i])**2 + (1.*dF1n_set2[i])**2)
    dF2u_set2[i] = sqrt((2.*dF2p_set2[i])**2 + (1.*dF2n_set2[i])**2)

    F1d_set2[i] = 2.*F1n_set2[i] + F1p_set2[i]
    F2d_set2[i] = 2.*F2n_set2[i] + F2p_set2[i]
    dF1d_set2[i] = sqrt((2.*dF1n_set2[i])**2 + (1.*dF1p_set2[i])**2)
    dF2d_set2[i] = sqrt((2.*dF2n_set2[i])**2 + (1.*dF2p_set2[i])**2)

    F1u_rat_set2[i] = F1u_set2[i]*Q2[i]**2
    dF1u_rat_set2[i] = dF1u_set2[i]*Q2[i]**2
    F1d_rat_set2[i] = F1d_set2[i]*Q2[i]**2
    dF1d_rat_set2[i] = dF1d_set2[i]*Q2[i]**2
    F2u_rat_set2[i] = F2u_set2[i]*Q2[i]**2/KAPPA_U
    dF2u_rat_set2[i] = dF2u_set2[i]*Q2[i]**2/KAPPA_U
    F2d_rat_set2[i] = F2d_set2[i]*Q2[i]**2/KAPPA_D
    dF2d_rat_set2[i] = dF2d_set2[i]*Q2[i]**2/KAPPA_D

    F1F2u_set2[i] = F2u_set2[i]/F1u_set2[i]/KAPPA_U
    dF1F2u_set2[i] = F1F2u_set2[i]*sqrt((dF1u_set2[i]/F1u_set2[i])**2 + (dF2u_set2[i]/F2u_set2[i])**2)
    F1F2d_set2[i] = F2d_set2[i]/F1d_set2[i]/KAPPA_D
    dF1F2d_set2[i] = F1F2d_set2[i]*sqrt((dF1d_set2[i]/F1d_set2[i])**2 + (dF2d_set2[i]/F2d_set2[i])**2)

    F1uF1d_set2[i] = F1d_set2[i]/F1u_set2[i]
    dF1uF1d_set2[i] = F1uF1d_set2[i]*sqrt((dF1u_set2[i]/F1u_set2[i])**2 + (dF1d_set2[i]/F1d_set2[i])**2)
    F2uF2d_set2[i] = F2d_set2[i]/F2u_set2[i]
    dF2uF2d_set2[i] = F2uF2d_set2[i]*sqrt((dF2u_set2[i]/F2u_set2[i])**2 + (dF2d_set2[i]/F2d_set2[i])**2)

# %% Notebook cell 68
# --- World + PRad + Tritium fit: use calibrated updated results ---

GEu_set3  = np.zeros(N, dtype=float)
GEd_set3  = np.zeros(N, dtype=float)
GMu_set3  = np.zeros(N, dtype=float)
GMd_set3  = np.zeros(N, dtype=float)
dGEu_set3 = np.zeros(N, dtype=float)
dGEd_set3 = np.zeros(N, dtype=float)
dGMu_set3 = np.zeros(N, dtype=float)
dGMd_set3 = np.zeros(N, dtype=float)

GEu_rat_set3  = np.zeros(N, dtype=float)
GEd_rat_set3  = np.zeros(N, dtype=float)
GMu_rat_set3  = np.zeros(N, dtype=float)
GMd_rat_set3  = np.zeros(N, dtype=float)
dGEu_rat_set3 = np.zeros(N, dtype=float)
dGEd_rat_set3 = np.zeros(N, dtype=float)
dGMu_rat_set3 = np.zeros(N, dtype=float)
dGMd_rat_set3 = np.zeros(N, dtype=float)

GEGMu_set3  = np.zeros(N, dtype=float)
GEGMd_set3  = np.zeros(N, dtype=float)
dGEGMu_set3 = np.zeros(N, dtype=float)
dGEGMd_set3 = np.zeros(N, dtype=float)

F1p_set3  = np.zeros(N, dtype=float)
F2p_set3  = np.zeros(N, dtype=float)
dF1p_set3 = np.zeros(N, dtype=float)
dF2p_set3 = np.zeros(N, dtype=float)
F1n_set3  = np.zeros(N, dtype=float)
F2n_set3  = np.zeros(N, dtype=float)
dF1n_set3 = np.zeros(N, dtype=float)
dF2n_set3 = np.zeros(N, dtype=float)

F1u_set3  = np.zeros(N, dtype=float)
F1d_set3  = np.zeros(N, dtype=float)
F2u_set3  = np.zeros(N, dtype=float)
F2d_set3  = np.zeros(N, dtype=float)
dF1u_set3 = np.zeros(N, dtype=float)
dF1d_set3 = np.zeros(N, dtype=float)
dF2u_set3 = np.zeros(N, dtype=float)
dF2d_set3 = np.zeros(N, dtype=float)

F1u_rat_set3  = np.zeros(N, dtype=float)
F1d_rat_set3  = np.zeros(N, dtype=float)
F2u_rat_set3  = np.zeros(N, dtype=float)
F2d_rat_set3  = np.zeros(N, dtype=float)
dF1u_rat_set3 = np.zeros(N, dtype=float)
dF1d_rat_set3 = np.zeros(N, dtype=float)
dF2u_rat_set3 = np.zeros(N, dtype=float)
dF2d_rat_set3 = np.zeros(N, dtype=float)

F1F2u_set3  = np.zeros(N, dtype=float)
F1F2d_set3  = np.zeros(N, dtype=float)
dF1F2u_set3 = np.zeros(N, dtype=float)
dF1F2d_set3 = np.zeros(N, dtype=float)

F1uF1d_set3  = np.zeros(N, dtype=float)
F2uF2d_set3  = np.zeros(N, dtype=float)
dF1uF1d_set3 = np.zeros(N, dtype=float)
dF2uF2d_set3 = np.zeros(N, dtype=float)

for i in range(0, N):

    # Proton inputs (calibrated updated)
    GEp_fit_use = GE_fit_updated_cali[i]
    GMp_fit_use = GM_fit_updated_cali[i]
    dGEp = abs(GE_pos_updated_cali[i] - GE_fit_updated_cali[i])
    dGMp = abs(GM_pos_updated_cali[i] - GM_fit_updated_cali[i])

    # Neutron GE from calibrated ratio (reconstruct absolute using GD)
    GEn_fit_use = GEn_fit_rat_updated_cali[i] * GD_updated[i]
    GEn_pos_use = GEn_pos_rat_updated_cali[i] * GD_updated[i]
    dGEn = abs(GEn_pos_use - GEn_fit_use)

    # Neutron GM inputs (calibrated updated)
    GMn_fit_use = GMn_fit_updated_cali[i]
    dGMn = abs(GMn_pos_updated_cali[i] - GMn_fit_updated_cali[i])

    # Flavor separation (Sachs)
    GEu_set3[i]  = 2.*GEp_fit_use + GEn_fit_use
    dGEu_set3[i] = sqrt((2.*dGEp)**2 + (1.*dGEn)**2)

    GEd_set3[i]  = 2.*GEn_fit_use + GEp_fit_use
    dGEd_set3[i] = sqrt((2.*dGEn)**2 + (1.*dGEp)**2)

    GMu_set3[i]  = 2.*GMp_fit_use + GMn_fit_use
    dGMu_set3[i] = sqrt((2.*dGMp)**2 + (1.*dGMn)**2)

    GMd_set3[i]  = 2.*GMn_fit_use + GMp_fit_use
    dGMd_set3[i] = sqrt((2.*dGMn)**2 + (1.*dGMp)**2)

    Gdip = 1./(1.+Q2[i]/0.71)**2
    GEu_rat_set3[i]  = GEu_set3[i]/(GEu0*Gdip)
    dGEu_rat_set3[i] = dGEu_set3[i]/(GEu0*Gdip)
    GEd_rat_set3[i]  = GEd_set3[i]/(GEd0*Gdip)
    dGEd_rat_set3[i] = dGEd_set3[i]/(GEd0*Gdip)

    GMu_rat_set3[i]  = GMu_set3[i]/(GMu0*Gdip)
    dGMu_rat_set3[i] = dGMu_set3[i]/(GMu0*Gdip)
    GMd_rat_set3[i]  = GMd_set3[i]/(GMd0*Gdip)
    dGMd_rat_set3[i] = dGMd_set3[i]/(GMd0*Gdip)

    GEGMu_set3[i]  = GEu_set3[i]/GMu_set3[i]
    dGEGMu_set3[i] = GEGMu_set3[i] * sqrt((dGEu_set3[i]/GEu_set3[i])**2 + (dGMu_set3[i]/GMu_set3[i])**2)
    GEGMd_set3[i]  = GEd_set3[i]/GMd_set3[i]
    dGEGMd_set3[i] = GEGMd_set3[i] * sqrt((dGEd_set3[i]/GEd_set3[i])**2 + (dGMd_set3[i]/GMd_set3[i])**2)

    tau_p = Q2[i]/4.0/(Mass_p**2)
    F1p_set3[i] = (GEp_fit_use + tau_p*GMp_fit_use)/(1.+tau_p)
    F2p_set3[i] = -(GEp_fit_use - GMp_fit_use)/(1.+tau_p)
    dF1p_set3[i] = sqrt((dGEp)**2 + (tau_p*dGMp)**2)/(1.+tau_p)
    dF2p_set3[i] = sqrt((dGEp)**2 + (dGMp)**2)/(1.+tau_p)

    tau_n = Q2[i]/4.0/(Mass_n**2)
    F1n_set3[i] = (GEn_fit_use + tau_n*GMn_fit_use)/(1.+tau_n)
    F2n_set3[i] = -(GEn_fit_use - GMn_fit_use)/(1.+tau_n)
    dF1n_set3[i] = sqrt((dGEn)**2 + (tau_n*dGMn)**2)/(1.+tau_n)
    dF2n_set3[i] = sqrt((dGEn)**2 + (dGMn)**2)/(1.+tau_n)

    F1u_set3[i] = 2.*F1p_set3[i] + F1n_set3[i]
    F2u_set3[i] = 2.*F2p_set3[i] + F2n_set3[i]
    dF1u_set3[i] = sqrt((2.*dF1p_set3[i])**2 + (1.*dF1n_set3[i])**2)
    dF2u_set3[i] = sqrt((2.*dF2p_set3[i])**2 + (1.*dF2n_set3[i])**2)

    F1d_set3[i] = 2.*F1n_set3[i] + F1p_set3[i]
    F2d_set3[i] = 2.*F2n_set3[i] + F2p_set3[i]
    dF1d_set3[i] = sqrt((2.*dF1n_set3[i])**2 + (1.*dF1p_set3[i])**2)
    dF2d_set3[i] = sqrt((2.*dF2n_set3[i])**2 + (1.*dF2p_set3[i])**2)

    F1u_rat_set3[i] = F1u_set3[i]*Q2[i]**2
    dF1u_rat_set3[i] = dF1u_set3[i]*Q2[i]**2
    F1d_rat_set3[i] = F1d_set3[i]*Q2[i]**2
    dF1d_rat_set3[i] = dF1d_set3[i]*Q2[i]**2
    F2u_rat_set3[i] = F2u_set3[i]*Q2[i]**2/KAPPA_U
    dF2u_rat_set3[i] = dF2u_rat_set3[i]*0.0 + dF2u_set3[i]*Q2[i]**2/KAPPA_U
    F2d_rat_set3[i] = F2d_set3[i]*Q2[i]**2/KAPPA_D
    dF2d_rat_set3[i] = dF2d_rat_set3[i]*0.0 + dF2d_set3[i]*Q2[i]**2/KAPPA_D

    F1F2u_set3[i] = F2u_set3[i]/F1u_set3[i]/KAPPA_U
    dF1F2u_set3[i] = F1F2u_set3[i]*sqrt((dF1u_set3[i]/F1u_set3[i])**2 + (dF2u_set3[i]/F2u_set3[i])**2)
    F1F2d_set3[i] = F2d_set3[i]/F1d_set3[i]/KAPPA_D
    dF1F2d_set3[i] = F1F2d_set3[i]*sqrt((dF1d_set3[i]/F1d_set3[i])**2 + (dF2d_set3[i]/F2d_set3[i])**2)

    F1uF1d_set3[i] = F1d_set3[i]/F1u_set3[i]
    dF1uF1d_set3[i] = F1uF1d_set3[i]*sqrt((dF1u_set3[i]/F1u_set3[i])**2 + (dF1d_set3[i]/F1d_set3[i])**2)
    F2uF2d_set3[i] = F2d_set3[i]/F2u_set3[i]
    dF2uF2d_set3[i] = F2uF2d_set3[i]*sqrt((dF2u_set3[i]/F2u_set3[i])**2 + (dF2d_set3[i]/F2d_set3[i])**2)

# %% Notebook cell 71
## Shared Flavor Separation plotting helpers

from matplotlib.lines import Line2D

FLAVOR_FIT_NAMES = (
    '2018 fit (PLB)',
    '2018 + updated $G_M^n$',
    'World + PRad + Tritium fit',
)
FLAVOR_FIT_COLORS = ('black', 'blue', 'red')
FLAVOR_FIT_GROUPS = ((0, 1), (0, 2), (0, 1, 2))
FLAVOR_COMPARISON_TITLES = (
    '2018 fit (PLB)\nvs 2018 + updated $G_M^n$',
    '2018 fit (PLB)\nvs World + PRad + Tritium fit',
    'All Fits',
)


def _flavor_positive_error(error):
    return np.abs(np.asarray(error, dtype=float))


def _flavor_relative_uncertainty(error, value):
    """Return sigma/|central|, masking exactly-zero central values."""
    error = _flavor_positive_error(error)
    value = np.asarray(value, dtype=float)
    result = np.full_like(value, np.nan, dtype=float)
    np.divide(error, np.abs(value), out=result, where=np.abs(value) > 0.0)
    return result


def _plot_flavor_single_fit(axis, x, values, errors, component_labels):
    styles = ('--', '-.')
    band_colors = ('tab:blue', 'tab:red')

    for component in range(2):
        value = np.asarray(values[component])
        error = _flavor_positive_error(errors[component])
        axis.plot(
            x, value,
            color='black', linestyle=styles[component], linewidth=1.6,
            label=component_labels[component], zorder=3,
        )
        axis.fill_between(
            x, value - error, value + error,
            edgecolor=band_colors[component],
            facecolor=band_colors[component],
            alpha=0.30, zorder=1,
        )


def _plot_flavor_fit_comparison(axis, x, values, errors, fit_indices,
                                show_bands=True):
    styles = ('--', '-.')
    band_alphas = (0.18, 0.14, 0.14)

    for fit_index in fit_indices:
        color = FLAVOR_FIT_COLORS[fit_index]
        for component in range(2):
            value = np.asarray(values[fit_index][component])
            error = _flavor_positive_error(errors[fit_index][component])
            axis.plot(
                x, value,
                color=color, linestyle=styles[component], linewidth=1.5,
                label=(FLAVOR_FIT_NAMES[fit_index]
                       if component == 0 else '_nolegend_'),
                zorder=3,
            )
            if show_bands:
                axis.fill_between(
                    x, value - error, value + error,
                    edgecolor=color, facecolor=color,
                    alpha=band_alphas[fit_index], zorder=1,
                )


def _format_flavor_panel(axis, xlim, ylim, xscale, xlabel, ylabel):
    axis.set_xlim(*xlim)
    axis.set_ylim(*ylim)
    axis.set_xscale(xscale)
    axis.set_xlabel(xlabel, fontsize=15)
    axis.set_ylabel(ylabel, fontsize=15)
    axis.xaxis.set_tick_params(width=1, length=6)
    axis.yaxis.set_tick_params(width=1, length=6)
    axis.tick_params(labelsize=12)


def _add_flavor_legend(axis, fit_indices, component_labels, loc):
    fit_handles = [
        Line2D(
            [0], [0], color=FLAVOR_FIT_COLORS[index], linewidth=1.8,
            label=FLAVOR_FIT_NAMES[index],
        )
        for index in fit_indices
    ]
    component_handles = [
        Line2D([0], [0], color='0.35', linestyle='--', linewidth=1.6,
               label=component_labels[0]),
        Line2D([0], [0], color='0.35', linestyle='-.', linewidth=1.6,
               label=component_labels[1]),
    ]
    axis.legend(
        handles=fit_handles + component_handles,
        loc=loc,
        fontsize=7.5 if len(fit_indices) == 3 else 8.5,
        frameon=False,
        handlelength=2.0,
        handletextpad=0.45,
        labelspacing=0.25,
        borderaxespad=0.35,
    )


def plot_flavor_grid(
        x, values_u, errors_u, values_d, errors_d,
        component_labels, xlabel, ylabel, xlim, ylim,
        xscale='linear', legend_loc='upper right',
        relative_uncertainty=False, relative_ylim=(0.0, 2.0)):
    """Plot three individual fits and the three requested comparisons."""
    fit_values = tuple(
        (np.asarray(values_u[index]), np.asarray(values_d[index]))
        for index in range(3)
    )
    fit_errors = tuple(
        (_flavor_positive_error(errors_u[index]),
         _flavor_positive_error(errors_d[index]))
        for index in range(3)
    )

    series = tuple(
        item for pair in fit_values + fit_errors for item in pair
    )
    if not all(len(item) == len(x) for item in series):
        raise ValueError('All Flavor Separation arrays must match the x grid')

    nrows = 3 if relative_uncertainty else 2
    figsize = (21, 16.5) if relative_uncertainty else (21, 11.5)
    figure, axes = plt.subplots(nrows=nrows, ncols=3, figsize=figsize)
    figure.subplots_adjust(
        left=0.06, right=0.985, bottom=0.07, top=0.96,
        hspace=0.34 if relative_uncertainty else 0.30,
        wspace=0.22,
    )

    # Row 1: the three fits individually, preserving the former panel style.
    for fit_index in range(3):
        axis = axes[0, fit_index]
        _plot_flavor_single_fit(
            axis, x, fit_values[fit_index], fit_errors[fit_index],
            component_labels,
        )
        axis.set_title(FLAVOR_FIT_NAMES[fit_index], fontsize=16)
        axis.legend(loc=legend_loc, fontsize=10, frameon=False)
        _format_flavor_panel(axis, xlim, ylim, xscale, xlabel, ylabel)

    # Row 2: fit 1 vs 2, fit 1 vs 3, then all fits.
    for column, fit_indices in enumerate(FLAVOR_FIT_GROUPS):
        axis = axes[1, column]
        _plot_flavor_fit_comparison(
            axis, x, fit_values, fit_errors, fit_indices,
            show_bands=True,
        )
        axis.set_title(FLAVOR_COMPARISON_TITLES[column], fontsize=14)
        _add_flavor_legend(axis, fit_indices, component_labels, legend_loc)
        _format_flavor_panel(axis, xlim, ylim, xscale, xlabel, ylabel)

    # Row 3, when requested: retain the original two relative-uncertainty
    # panels.  Each panel contains all three fits for one component.
    if relative_uncertainty:
        relative_values = tuple(
            (
                _flavor_relative_uncertainty(
                    fit_errors[index][0], fit_values[index][0]
                ),
                _flavor_relative_uncertainty(
                    fit_errors[index][1], fit_values[index][1]
                ),
            )
            for index in range(3)
        )

        for component in range(2):
            axis = axes[2, component]
            linestyle = '--' if component == 0 else '-.'
            for fit_index in range(3):
                axis.plot(
                    x, relative_values[fit_index][component],
                    color=FLAVOR_FIT_COLORS[fit_index],
                    linestyle=linestyle, linewidth=1.6,
                    label=FLAVOR_FIT_NAMES[fit_index],
                )
            axis.set_title(
                f'Relative uncertainty of {component_labels[component]}',
                fontsize=14,
            )
            axis.legend(loc='upper left', fontsize=9, frameon=False)
            _format_flavor_panel(
                axis, xlim, relative_ylim, xscale,
                xlabel, 'Relative uncertainty',
            )

        axes[2, 2].axis('off')

    return figure, axes

# %% Notebook cell 72
## Flavor-separated $G_E^{u/d}$ vs $Q^2$ (2x3)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(GEu, GEu_set2, GEu_set3),
    errors_u=(dGEu, dGEu_set2, dGEu_set3),
    values_d=(GEd, GEd_set2, GEd_set3),
    errors_d=(dGEd, dGEd_set2, dGEd_set3),
    component_labels=(r'$G_E^u$', r'$G_E^d$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$G_E^{u/d}$',
    xlim=(1e-3, 10.0),
    ylim=(-0.1, 2.2),
    xscale='log',
    legend_loc='upper right',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_GE_6panel')

# %% Notebook cell 73
## Flavor-separated $G_E^{u/d}$ vs $z$ (2x3)

f1, ax = plot_flavor_grid(
    x=Z,
    values_u=(GEu, GEu_set2, GEu_set3),
    errors_u=(dGEu, dGEu_set2, dGEu_set3),
    values_d=(GEd, GEd_set2, GEd_set3),
    errors_d=(dGEd, dGEd_set2, dGEd_set3),
    component_labels=(r'$G_E^u$', r'$G_E^d$'),
    xlabel=r'$z$',
    ylabel=r'$G_E^{u/d}$',
    xlim=(-0.7, 1.2),
    ylim=(-0.2, 2.2),
    xscale='linear',
    legend_loc='upper right',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_GE_Z_6panel')

# %% Notebook cell 76
## Flavor-separated $G_M^{u/d}$ vs $Q^2$ (2x3)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(GMu, GMu_set2, GMu_set3),
    errors_u=(dGMu, dGMu_set2, dGMu_set3),
    values_d=(GMd, GMd_set2, GMd_set3),
    errors_d=(dGMd, dGMd_set2, dGMd_set3),
    component_labels=(r'$G_M^u$', r'$G_M^d$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$G_M^{u/d}$',
    xlim=(Q2_min, 10.0),
    ylim=(-1.2, 3.6),
    xscale='log',
    legend_loc='upper right',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_GM_6panel')

# %% Notebook cell 79
## Normalized $G_E^{u/d}$ vs $Q^2$ (2x3)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(GEu_rat, GEu_rat_set2, GEu_rat_set3),
    errors_u=(dGEu_rat, dGEu_rat_set2, dGEu_rat_set3),
    values_d=(GEd_rat, GEd_rat_set2, GEd_rat_set3),
    errors_d=(dGEd_rat, dGEd_rat_set2, dGEd_rat_set3),
    component_labels=(r'$G_E^u/[G_E^u(0)G_D]$', r'$G_E^d/[G_E^d(0)G_D]$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$G_E^{u/d}/[G_E^{u/d}(0)G_D]$',
    xlim=(Q2_min, 10.0),
    ylim=(0.3, 1.9),
    xscale='linear',
    legend_loc='lower left',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_GErat_6panel')

# %% Notebook cell 80
## Normalized $G_E^{u/d}$ vs $Q^2$ (2x3, log)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(GEu_rat, GEu_rat_set2, GEu_rat_set3),
    errors_u=(dGEu_rat, dGEu_rat_set2, dGEu_rat_set3),
    values_d=(GEd_rat, GEd_rat_set2, GEd_rat_set3),
    errors_d=(dGEd_rat, dGEd_rat_set2, dGEd_rat_set3),
    component_labels=(r'$G_E^u/[G_E^u(0)G_D]$', r'$G_E^d/[G_E^d(0)G_D]$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$G_E^{u/d}/[G_E^{u/d}(0)G_D]$',
    xlim=(Q2_min, 10.0),
    ylim=(0.51, 1.79),
    xscale='log',
    legend_loc='upper left',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_GErat_log_6panel')

# %% Notebook cell 83
## Normalized $G_M^{u/d}$ vs $Q^2$ (2x3)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(GMu_rat, GMu_rat_set2, GMu_rat_set3),
    errors_u=(dGMu_rat, dGMu_rat_set2, dGMu_rat_set3),
    values_d=(GMd_rat, GMd_rat_set2, GMd_rat_set3),
    errors_d=(dGMd_rat, dGMd_rat_set2, dGMd_rat_set3),
    component_labels=(r'$G_M^u/[G_M^u(0)G_D]$', r'$G_M^d/[G_M^d(0)G_D]$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$G_M^{u/d}/[G_M^{u/d}(0)G_D]$',
    xlim=(Q2_min, 10.0),
    ylim=(0.51, 1.15),
    xscale='linear',
    legend_loc='lower left',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_GMrat_6panel')

# %% Notebook cell 84
## Normalized $G_M^{u/d}$ vs $Q^2$ (2x3, log)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(GMu_rat, GMu_rat_set2, GMu_rat_set3),
    errors_u=(dGMu_rat, dGMu_rat_set2, dGMu_rat_set3),
    values_d=(GMd_rat, GMd_rat_set2, GMd_rat_set3),
    errors_d=(dGMd_rat, dGMd_rat_set2, dGMd_rat_set3),
    component_labels=(r'$G_M^u/[G_M^u(0)G_D]$', r'$G_M^d/[G_M^d(0)G_D]$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$G_M^{u/d}/[G_M^{u/d}(0)G_D]$',
    xlim=(Q2_min, 10.0),
    ylim=(0.51, 1.15),
    xscale='log',
    legend_loc='lower left',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_GMrat_log_6panel')

# %% Notebook cell 86
## Flavor-separated $F_1^{u/d}$ vs $Q^2$ (2x3)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(F1u, F1u_set2, F1u_set3),
    errors_u=(dF1u, dF1u_set2, dF1u_set3),
    values_d=(F1d, F1d_set2, F1d_set3),
    errors_d=(dF1d, dF1d_set2, dF1d_set3),
    component_labels=(r'$F_1^u$', r'$F_1^d$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$F_1^{u/d}$',
    xlim=(Q2_min, 10.0),
    ylim=(0.0, 2.4),
    xscale='log',
    legend_loc='upper right',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_F1_6panel')

# %% Notebook cell 87
## $Q^4F_1^{u/d}$ vs $Q^2$ (2x3)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(F1u_rat, F1u_rat_set2, F1u_rat_set3),
    errors_u=(dF1u_rat, dF1u_rat_set2, dF1u_rat_set3),
    values_d=(F1d_rat, F1d_rat_set2, F1d_rat_set3),
    errors_d=(dF1d_rat, dF1d_rat_set2, dF1d_rat_set3),
    component_labels=(r'$Q^4F_1^u$', r'$Q^4F_1^d$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$Q^4F_1^{u/d}$ $[\mathrm{GeV}^4]$',
    xlim=(Q2_min, 10.0),
    ylim=(-0.1, 1.4),
    xscale='linear',
    legend_loc='upper left',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_F1rat_6panel')

# %% Notebook cell 88
## $Q^4F_1^{u/d}$ vs $Q^2$ (2x3, log)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(F1u_rat, F1u_rat_set2, F1u_rat_set3),
    errors_u=(dF1u_rat, dF1u_rat_set2, dF1u_rat_set3),
    values_d=(F1d_rat, F1d_rat_set2, F1d_rat_set3),
    errors_d=(dF1d_rat, dF1d_rat_set2, dF1d_rat_set3),
    component_labels=(r'$Q^4F_1^u$', r'$Q^4F_1^d$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$Q^4F_1^{u/d}$ $[\mathrm{GeV}^4]$',
    xlim=(Q2_min, 10.0),
    ylim=(-0.05, 1.5),
    xscale='log',
    legend_loc='upper left',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_F1rat_log_6panel')

# %% Notebook cell 90
## Flavor-separated $F_2^{u/d}$ vs $Q^2$ (2x3)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(F2u, F2u_set2, F2u_set3),
    errors_u=(dF2u, dF2u_set2, dF2u_set3),
    values_d=(F2d, F2d_set2, F2d_set3),
    errors_d=(dF2d, dF2d_set2, dF2d_set3),
    component_labels=(r'$F_2^u$', r'$F_2^d$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$F_2^{u/d}$',
    xlim=(Q2_min, 10.0),
    ylim=(-2.2, 2.0),
    xscale='log',
    legend_loc='upper right',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_F2_6panel')

# %% Notebook cell 91
## $\kappa^{-1}Q^4F_2^{u/d}$ vs $Q^2$ (2x3)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(F2u_rat, F2u_rat_set2, F2u_rat_set3),
    errors_u=(dF2u_rat, dF2u_rat_set2, dF2u_rat_set3),
    values_d=(F2d_rat, F2d_rat_set2, F2d_rat_set3),
    errors_d=(dF2d_rat, dF2d_rat_set2, dF2d_rat_set3),
    component_labels=(r'$\kappa_u^{-1}Q^4F_2^u$', r'$\kappa_d^{-1}Q^4F_2^d$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$\kappa_{u/d}^{-1}Q^4F_2^{u/d}$ $[\mathrm{GeV}^4]$',
    xlim=(Q2_min, 10.0),
    ylim=(0.0, 0.27),
    xscale='linear',
    legend_loc='lower center',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_F2rat_6panel')

# %% Notebook cell 92
## $\kappa^{-1}Q^4F_2^{u/d}$ vs $Q^2$ (2x3, log)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(F2u_rat, F2u_rat_set2, F2u_rat_set3),
    errors_u=(dF2u_rat, dF2u_rat_set2, dF2u_rat_set3),
    values_d=(F2d_rat, F2d_rat_set2, F2d_rat_set3),
    errors_d=(dF2d_rat, dF2d_rat_set2, dF2d_rat_set3),
    component_labels=(r'$\kappa_u^{-1}Q^4F_2^u$', r'$\kappa_d^{-1}Q^4F_2^d$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$\kappa_{u/d}^{-1}Q^4F_2^{u/d}$ $[\mathrm{GeV}^4]$',
    xlim=(Q2_min, 10.0),
    ylim=(0.0, 0.27),
    xscale='log',
    legend_loc='upper left',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_F2rat_log_6panel')

# %% Notebook cell 94
## $\kappa^{-1}F_2/F_1$ with relative uncertainty (3x3)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(F1F2u, F1F2u_set2, F1F2u_set3),
    errors_u=(dF1F2u, dF1F2u_set2, dF1F2u_set3),
    values_d=(F1F2d, F1F2d_set2, F1F2d_set3),
    errors_d=(dF1F2d, dF1F2d_set2, dF1F2d_set3),
    component_labels=(r'$\kappa_u^{-1}F_2^u/F_1^u$', r'$\kappa_d^{-1}F_2^d/F_1^d$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$\kappa_{u/d}^{-1}F_2^{u/d}/F_1^{u/d}$',
    xlim=(Q2_min, 10.0),
    ylim=(0.0, 3.5),
    xscale='linear',
    legend_loc='upper left',
    relative_uncertainty=True,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_F1F2_8panel')

# %% Notebook cell 95
## $\kappa^{-1}F_2/F_1$ with relative uncertainty (3x3, log)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(F1F2u, F1F2u_set2, F1F2u_set3),
    errors_u=(dF1F2u, dF1F2u_set2, dF1F2u_set3),
    values_d=(F1F2d, F1F2d_set2, F1F2d_set3),
    errors_d=(dF1F2d, dF1F2d_set2, dF1F2d_set3),
    component_labels=(r'$\kappa_u^{-1}F_2^u/F_1^u$', r'$\kappa_d^{-1}F_2^d/F_1^d$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$\kappa_{u/d}^{-1}F_2^{u/d}/F_1^{u/d}$',
    xlim=(Q2_min, 10.0),
    ylim=(0.0, 3.0),
    xscale='log',
    legend_loc='upper left',
    relative_uncertainty=True,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_F1F2_log_8panel')

# %% Notebook cell 96
## Flavor-separated $d/u$ ratios vs $Q^2$ (2x3)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(F1uF1d, F1uF1d_set2, F1uF1d_set3),
    errors_u=(dF1uF1d, dF1uF1d_set2, dF1uF1d_set3),
    values_d=(F2uF2d, F2uF2d_set2, F2uF2d_set3),
    errors_d=(dF2uF2d, dF2uF2d_set2, dF2uF2d_set3),
    component_labels=(r'$F_1^d/F_1^u$', r'$F_2^d/F_2^u$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$F_{1/2}^d/F_{1/2}^u$',
    xlim=(Q2_min, 10.0),
    ylim=(-1.42, 0.6),
    xscale='linear',
    legend_loc='center left',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_F1F2_du_ratio_6panel')

# %% Notebook cell 97
## Flavor-separated $d/u$ ratios vs $Q^2$ (2x3, log)

f1, ax = plot_flavor_grid(
    x=Q2,
    values_u=(F1uF1d, F1uF1d_set2, F1uF1d_set3),
    errors_u=(dF1uF1d, dF1uF1d_set2, dF1uF1d_set3),
    values_d=(F2uF2d, F2uF2d_set2, F2uF2d_set3),
    errors_d=(dF2uF2d, dF2uF2d_set2, dF2uF2d_set3),
    component_labels=(r'$F_1^d/F_1^u$', r'$F_2^d/F_2^u$'),
    xlabel=r'$Q^2$ $[\mathrm{GeV}^2]$',
    ylabel=r'$F_{1/2}^d/F_{1/2}^u$',
    xlim=(Q2_min, 10.0),
    ylim=(-1.42, 0.6),
    xscale='log',
    legend_loc='center left',
    relative_uncertainty=False,
    relative_ylim=(0.0, 2.0),
)

save_notebook_figure(f1, 'Quarks_F1F2_du_ratio_log_6panel')

# %% Notebook cell 98
## Flavor-separated $F_2^u/F_1^u$ (2x3)

def plot_single_flavor_ratio_grid(values, errors, ratio_label, ylabel, ylim, png_name):
    fit_values = tuple(np.asarray(value, dtype=float) for value in values)
    fit_errors = tuple(np.abs(np.asarray(error, dtype=float)) for error in errors)
    if not all(len(value) == len(Q2) for value in fit_values + fit_errors):
        raise ValueError('Flavor F2/F1 arrays must match the Q2 grid')

    figure, axes = plt.subplots(2, 3, figsize=(21, 11.5), sharex=True, sharey=True)
    figure.subplots_adjust(left=0.06, right=0.985, bottom=0.08, top=0.94,
                          hspace=0.30, wspace=0.22)

    for fit_index in range(3):
        axis = axes[0, fit_index]
        axis.plot(Q2, fit_values[fit_index], color='black', linewidth=1.8,
                  label=ratio_label, zorder=3)
        axis.fill_between(Q2, fit_values[fit_index] - fit_errors[fit_index],
                          fit_values[fit_index] + fit_errors[fit_index],
                          color='tab:blue', alpha=0.30, zorder=1)
        axis.set_title(FLAVOR_FIT_NAMES[fit_index], fontsize=16)
        axis.legend(loc='lower left', fontsize=9, frameon=False)

    for column, fit_indices in enumerate(FLAVOR_FIT_GROUPS):
        axis = axes[1, column]
        for fit_index in fit_indices:
            axis.plot(Q2, fit_values[fit_index],
                      color=FLAVOR_FIT_COLORS[fit_index], linewidth=1.7,
                      label=FLAVOR_FIT_NAMES[fit_index], zorder=3)
            axis.fill_between(Q2, fit_values[fit_index] - fit_errors[fit_index],
                              fit_values[fit_index] + fit_errors[fit_index],
                              color=FLAVOR_FIT_COLORS[fit_index],
                              alpha=0.16, zorder=1)
        axis.set_title(FLAVOR_COMPARISON_TITLES[column], fontsize=14)
        axis.legend(loc='lower left', fontsize=8 if len(fit_indices) == 3 else 8.5,
                    frameon=False, handlelength=2.0, labelspacing=0.25)

    for row in range(2):
        for column in range(3):
            axis = axes[row, column]
            axis.set_xscale('log')
            axis.set_xlim(Q2_min, 10.0)
            axis.set_ylim(*ylim)
            axis.set_xlabel(r'$Q^2$ $[\mathrm{GeV}^2]$', fontsize=15)
            axis.set_ylabel(ylabel, fontsize=15)
            axis.tick_params(labelsize=12)

    save_notebook_figure(figure, png_name)
    return figure, axes

F2F1u = tuple(KAPPA_U * np.asarray(value, dtype=float) for value in
              (F1F2u, F1F2u_set2, F1F2u_set3))
dF2F1u = tuple(abs(KAPPA_U) * np.abs(np.asarray(error, dtype=float)) for error in
               (dF1F2u, dF1F2u_set2, dF1F2u_set3))
f1, ax = plot_single_flavor_ratio_grid(
    F2F1u, dF2F1u, r'$F_2^u/F_1^u$', r'$F_2^u/F_1^u$',
    (-0.0, 1.2), 'Quarks_F2uF1u_6panel')

# %% Notebook cell 99
## Flavor-separated $F_2^d/F_1^d$ (2x3)

F2F1d = tuple(KAPPA_D * np.asarray(value, dtype=float) for value in
              (F1F2d, F1F2d_set2, F1F2d_set3))
dF2F1d = tuple(abs(KAPPA_D) * np.abs(np.asarray(error, dtype=float)) for error in
               (dF1F2d, dF1F2d_set2, dF1F2d_set3))
f1, ax = plot_single_flavor_ratio_grid(
    F2F1d, dF2F1d, r'$F_2^d/F_1^d$', r'$F_2^d/F_1^d$',
    (-6.5, 1), 'Quarks_F2dF1d_6panel')

# %% Notebook cell 101

## Export the complete figure set as one PDF; no individual images.
pdf_output = Path('output/pdf/FormFactors_PRad_Tritium.pdf')
pdf_output.parent.mkdir(parents=True, exist_ok=True)
missing_plots = [key for key, _ in PLOT_SPECS if key not in PLOT_FIGURES]
if missing_plots:
    raise RuntimeError(f'Run all plotting cells first. Missing: {missing_plots}')

with PdfPages(pdf_output) as pdf:
    metadata = pdf.infodict()
    metadata['Title'] = 'Nucleon electromagnetic form factors: PRad and Tritium'
    metadata['Author'] = 'Form-factor analysis'
    metadata['Subject'] = 'Proton, neutron and flavor-separated form factors'
    for page_number, (plot_key, plot_title) in enumerate(PLOT_SPECS, start=1):
        figure = PLOT_FIGURES[plot_key]
        # Keep large labels clear of tick labels on every panel.
        for ax in figure.axes:
            ax.yaxis.labelpad = max(ax.yaxis.labelpad, 12)
        page_header = figure.text(0.5, 1.035,
            f'Figure {page_number:02d}/{len(PLOT_SPECS):02d}: {plot_title}',
            ha='center', va='bottom', fontsize=15, fontweight='bold',
            transform=figure.transFigure)
        try:
            pdf.savefig(figure, bbox_inches='tight',
                        bbox_extra_artists=(page_header,), pad_inches=0.36)
        finally:
            page_header.remove()
print(f'Combined PDF: {pdf_output.resolve()}')
print(f'Figures exported: {len(PLOT_SPECS)}')


# %% Notebook cell 102

# Validate plotted centers, errors, scatter inputs, and output scope.
_p = np.loadtxt('plotdata/final/proton_lookup.dat',skiprows=1,max_rows=2000)
_e = np.loadtxt('plotdata/final/GEn_lookup.dat')
_m = np.loadtxt('plotdata/final/GMn_lookup.dat',delimiter=',',skiprows=1)
assert np.allclose(GE_fit_rat_updated_cali,_p[:,6])
assert np.allclose(GM_fit_rat_updated_cali,_p[:,8])
assert np.allclose(GEn_fit_rat_updated_cali,_e[:,2]/_e[:,4])
assert np.allclose(GMn_fit_rat_updated_cali,_m[:,1])
assert np.allclose(dGEGDn_updated_cali,_e[:,3]/_e[:,4])
assert np.allclose(dGMGDn_updated_cali,_m[:,2])
assert len(Q2e_data_sr)==38 and len(Q2m_data_sr)==33 and len(Q2_Tritium)==10 and len(Q2_pol)==69
assert len(PLOT_FIGURES)==34
for _fig in PLOT_FIGURES.values():
    _texts=[o.get_text() for o in _fig.findobj() if hasattr(o,'get_text')]
    assert not any(any(w in t.lower() for w in ['org','sbs','tyler','haocen','2019 fit']) for t in _texts)
for _key in ['Neutron_GEGD_World','Neutron_GMGD_Tritium','Proton_GEGM']:
    _ax=PLOT_FIGURES[_key].axes[0]
    for _container in _ax.containers:
        if hasattr(_container,'lines') and _container.lines[0] is not None:
            _label=_container.get_label()
            if _label in ('World data','World data'):
                assert _container.lines[0].get_color()=='m'
            if _label=='Tritium data (total error)':
                assert _container.lines[0].get_color()=='b'
assert not list(Path('.').rglob('*.png'))
import json
_result=dict(figures=34,introduction_pages=0,lookup_centers='passed',neutron_direct_fit_errors='passed',counts=dict(GEn_world=38,GMn_world=33,Tritium=10,proton_polarization=69),world_color='purple',Tritium_color='blue',PNG_files=0)
Path('plotdata/final/notebook_validation.json').write_text(json.dumps(_result,indent=2))
print(_result)


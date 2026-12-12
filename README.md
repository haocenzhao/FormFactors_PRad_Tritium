# FormFactors: PRad + Tritium

This repository fits the nucleon electromagnetic form factors with the bounded
**z expansion**. The final configuration uses `kmax=12` for the proton and
`kmax=10` for the neutron.

- **GEp and GMp** are fitted jointly to Mainz and world cross sections,
  polarization ratios, and PRad cross sections.
- **GEn** is fitted to the complete February 7, 2017 world-data table.
- **GMn** is fitted to the world-data table from the same release and 10
  Tritium data points.

The repository includes the input data, starting coefficients, final fit
results, covariance matrices, and lookup tables needed to reproduce the figures
from a standalone clone.

## Quick start

Use **Python 3.11**. The versions in `requirements.txt` were used to produce
the saved results.

```bash
git clone https://github.com/haocenzhao/FormFactors_PRad_Tritium.git
cd FormFactors_PRad_Tritium
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt

# Replot the saved results without refitting.
bash plot_only.sh
```

The script generates a 34-page PDF at
`ff_three_sets/output/pdf/FormFactors_PRad_Tritium.pdf`. The PDF is generated
locally and ignored by Git. It opens with the first figure.

The scripts use `.venv/bin/python` when available, then check for a virtual
environment in a sibling `FormFactors/` checkout, and otherwise use `python3`.
Set `FF_PYTHON` to select an interpreter explicitly.

```bash
FF_PYTHON=/absolute/path/to/python bash plot_only.sh
```

## Repository layout

```text
.
├── proton_fit/
│   ├── FF_loaddata.py                 # Proton data loader
│   ├── FF_sumrules_leastsq.py         # Joint GEp and GMp fit
│   ├── FF_sumrules_coverr.py          # Covariance propagation and lookup tables
│   ├── FF_funcs.py
│   ├── fitff                         # Fit entry point, kmax=12
│   ├── run_coverr.py
│   ├── data/                         # Proton fit inputs
│   ├── seeds/                        # Starting coefficients
│   └── results/z12/                  # Final fit and out_ lookup tables
├── neutron_fit/
│   ├── FF_loaddata.py                 # World, high-Q², and Tritium data loader
│   ├── neut_FF_sumrules_leastsq.py    # Separate GEn and GMn fits
│   ├── neut_FF_sumrules_coverr.py     # Covariance propagation and lookup tables
│   ├── FF_funcs.py
│   ├── fitff                         # Fit entry point, kmax=10 (1=GEn, 2=GMn)
│   ├── run_coverr.py
│   ├── data/
│   ├── seeds/
│   └── results/z10/                  # Final fits, full covariances, and lookups
├── ff_three_sets/
│   ├── plot_new.py                   # Generates all 34 figures
│   ├── plot_new.ipynb                # Notebook version of the plotting code
│   ├── GetFF.py                      # Interface to the 2018 parameterization
│   ├── data/                         # World data points used in the plots
│   ├── plotdata/final/               # Current lookups and Tritium data points
│   └── plotdata/reference/           # Lookup tables for comparison curves
├── docs/fit_settings.txt             # Detailed settings (in Chinese)
├── sync_plot_inputs.py               # Copies fit results into the plotting inputs
├── run_all.sh                        # Refit, generate lookups, sync, and plot
├── plot_only.sh                      # Sync and plot
├── requirements.txt
├── manifest.json                     # SHA-256 checksums for included files
└── validation.json                   # Data counts and convergence diagnostics
```

## Data and constraints

| Fit | Input | Points |
|---|---|---:|
| GEp and GMp | Rebinned Mainz cross sections | 657 |
| GEp and GMp | World cross sections | 569 |
| GEp and GMp | Polarization ratios | 69 |
| GEp and GMp | PRad cross sections | 66 |
| GEn | `GLOBFIT17_gen_feb07.out` | 38 |
| GMn | `GLOBFIT17_gmn_feb07.out` | 33 |
| GMn | `Tritium_GMn_2024.dat` | 10 |

The fits read both neutron world-data tables in full. The GMn world data have
seven experiment normalization parameters. The GEn and Tritium data use fixed
normalizations.

The Tritium file has three columns, `Q2, GMn/(mu_n*GD), err_total`. The total
uncertainty combines the published components in quadrature.

```text
err_total = sqrt(err_uncorrelated^2 + err_correlated^2)
```

The fit treats the ten measurements as independent and weights each by its
total uncertainty. On loading, the code multiplies the central values by
`mu_n*GD` and the uncertainties by `abs(mu_n)*GD`.

The high-Q² theory constraints are at 10.5 and 200 GeV² for GEn and at 50 and
200 GeV² for GMn. Direct radius constraints specify the low-Q² behavior.

## Fit method and fixed settings

```text
G(Q²) = sum[k=0…kmax] a_k z(Q²)^k
z = (sqrt(tcut+Q²) − sqrt(tcut−t0)) / (sqrt(tcut+Q²) + sqrt(tcut−t0))
```

The normalization condition and four asymptotic sum rules determine a₀ and the
four highest-order coefficients, leaving `nmax=kmax−4` free coefficients per
form factor.

| Setting | Proton | Neutron |
|---|---|---|
| kmax | 12 | 10 |
| Free coefficients per form factor | 8 | 6 |
| t₀ | −0.7 GeV² | −0.7 GeV² |
| tcut | 4mπ² = 0.0779191396 GeV² | 4mπ² = 0.0779191396 GeV² |
| Q² cutoff | 1000 GeV² | 1000 GeV² |
| Gaussian prior width for normalized coefficients | 5 | 5 |
| Coefficients with Gaussian priors | a₁ through a₁₂ per form factor | a₁ through a₆ per form factor (free coefficients) |
| Electric radius constraint | rE = 0.8409 ± 0.0001 fm | rE² = −0.116 ± 0.004 fm² |
| Magnetic radius constraint | rM = 0.851 ± 0.0001 fm | rM = 0.870 ± 0.003 fm |
| Optimizer | `scipy.optimize.leastsq` | `scipy.optimize.leastsq` |
| ftol | 1e−14 | 1e−14 |

The code scales the magnetic coefficient prior widths by the magnitude of the
magnetic moment. Radius constraints enter both the central-value fit and
covariance calculation. The 2018 curves are included for comparison.

The fits read starting form-factor coefficients from each `seeds/` directory and
initialize experiment normalization parameters to 1. The neutron `.npz` files
record the fitted parameters, full covariance matrix, residuals, and starting
parameter vector.

## Refit the data

Run the following command from the repository root.

```bash
bash run_all.sh
```

This refits the proton, GEn, and GMn in order, generates lookup tables, syncs the
plot inputs, and exports the PDF. It overwrites the saved results. All required
fit data are included in the repository.

To rerun individual fits and generate their lookup tables, choose the
corresponding line below from the repository root after creating `.venv`.

```bash
PYTHON="$(pwd)/.venv/bin/python"

(cd proton_fit && FF_PYTHON="$PYTHON" bash fitff && "$PYTHON" run_coverr.py)
(cd neutron_fit && FF_PYTHON="$PYTHON" bash fitff 1 && "$PYTHON" run_coverr.py 1)
(cd neutron_fit && FF_PYTHON="$PYTHON" bash fitff 2 && "$PYTHON" run_coverr.py 2)

# Sync and plot the updated results.
bash plot_only.sh
```

## Saved results and uncertainties

| Fit | Total χ² | Convergence status (`ier`) |
|---|---:|---:|
| Proton | 1251.55733085 | 2 |
| GEn | 24.48373917 | 2 |
| GMn | 34.28995024 | 2 |

- The main `.dat` files under `results/` contain coefficients, covariance
  information, sum rules, normalization parameters, and fit diagnostics.
- The `out_*.dat` files tabulate the form factors on a Q² grid. The neutron
  columns are `Q2_GeV2, z, Gn, dGn, GD`. `Gn` is the unnormalized form factor
  and `dGn` is its positive uncertainty.
- `ff_three_sets/plotdata/final/GMn_lookup.dat` is a three-column CSV with
  `Q2_GeV2, GMn/(mu_n*GD), positive_error`.
- The saved covariances are unscaled by reduced χ². The normalized neutron
  bands divide the fit lookup uncertainties by `GD` for GEn and
  `abs(mu_n)*GD` for GMn.
- The proton plots use the uncertainty adjustment
  `sqrt(abs(old_total² − old_fit² + new_fit²))`.
- The uncertainty propagation for derived quantities omits covariance between
  different form factors. A ratio's uncertainty band is suppressed where the
  denominator's uncertainty interval includes zero.

Refits may vary slightly with NumPy and SciPy versions and solver termination.
The saved coefficients and lookup tables reproduce the reference figures.

## Plotting conventions

The current curves and uncertainty bands use the saved lookup tables. The
comparison curves are labeled `2018 fit (PLB)`. World data points are purple
and Tritium points are blue. PRad enters the proton fit through cross-section
measurements, so the form-factor plots contain no separate PRad markers.

`bash plot_only.sh` calls `sync_plot_inputs.py` to align the plotted neutron
world points with the fit inputs. The 34-page PDF covers Sachs, Dirac and Pauli,
and flavor-separated form factors. PDF is the only figure output format.

## References

- Z. Ye, J. Arrington, R. J. Hill, and G. Lee, *Proton and neutron electromagnetic
  form factors and uncertainties*, Physics Letters B **777** (2018), 8–15.
  [DOI](https://doi.org/10.1016/j.physletb.2017.11.023)
- Tritium GMn measurements, Physical Review Letters **132** (2024), 162501,
  Table I. [DOI](https://doi.org/10.1103/PhysRevLett.132.162501)

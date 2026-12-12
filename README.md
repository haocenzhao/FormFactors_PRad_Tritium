# FormFactors: PRad + Tritium

核子电磁形状因子的有界 **z expansion** 拟合及绘图代码。本仓库保存确定的最终配置：proton 的 `kmax=12`，neutron 的 `kmax=10`。

- **GEp、GMp**：联合拟合 Mainz、world 截面、极化比值和 PRad 截面。
- **GEn**：拟合完整的 2017 feb07 world 数据。
- **GMn**：拟合同版 world 数据和 10 个 Tritium 数据点。

数据、初始系数、最终拟合结果、协方差和 lookup table 都包含在仓库内。独立克隆即可重画全部图，不需要同级 SBS、org 或测试工程。

## 快速开始

建议使用 **Python 3.11**。`requirements.txt` 记录生成当前结果时使用的库版本。

```bash
git clone https://github.com/haocenzhao/FormFactors_PRad_Tritium.git
cd FormFactors_PRad_Tritium
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt

# 使用仓库中保存的最终结果重新画图，不重新拟合
bash plot_only.sh
```

完整图集为 [FormFactors_PRad_Tritium.pdf](ff_three_sets/output/pdf/FormFactors_PRad_Tritium.pdf)：**34 页，无介绍页，只输出 PDF**。

脚本优先选择本仓库 `.venv/bin/python`；本地工作区也兼容同级 `FormFactors/.venv`，否则使用 `python3`。可显式指定解释器：

```bash
FF_PYTHON=/absolute/path/to/python bash plot_only.sh
```

## 目录结构

```text
.
├── proton_fit/
│   ├── FF_loaddata.py                 # proton 数据加载
│   ├── FF_sumrules_leastsq.py         # GEp/GMp 联合拟合
│   ├── FF_sumrules_coverr.py          # 协方差传播及 lookup
│   ├── FF_funcs.py
│   ├── fitff                         # 固定 kmax=12 的拟合入口
│   ├── run_coverr.py
│   ├── data/                         # 所有 proton 输入
│   ├── seeds/                        # 启动拟合所用系数
│   └── results/z12/                  # 最终 fit 与 out_ lookup
├── neutron_fit/
│   ├── FF_loaddata.py                 # world/HQ/Tritium 数据加载
│   ├── neut_FF_sumrules_leastsq.py    # GEn 或 GMn 单独拟合
│   ├── neut_FF_sumrules_coverr.py     # 协方差传播及 lookup
│   ├── FF_funcs.py
│   ├── fitff                         # 固定 kmax=10；1=GEn，2=GMn
│   ├── run_coverr.py
│   ├── data/
│   ├── seeds/
│   └── results/z10/                  # 最终 fit、完整协方差及 lookup
├── ff_three_sets/
│   ├── plot_new.py                   # 正式绘图入口，34 幅图
│   ├── plot_new.ipynb                # 同源 notebook
│   ├── GetFF.py                      # 2018 历史参数化接口
│   ├── data/                         # 画图使用的 world 散点
│   ├── plotdata/final/               # 当前拟合 lookup 和 Tritium 散点
│   ├── plotdata/reference/           # 历史比较所需 lookup
│   └── output/pdf/                   # 完整图集
├── docs/fit_settings.txt             # 更详细的参数与绘图约定
├── sync_plot_inputs.py               # 从最终结果同步绘图输入
├── run_all.sh                        # fit → lookup → 同步 → 画图
├── plot_only.sh                      # 同步 → 画图
├── requirements.txt
├── manifest.json                     # 文件 SHA256 记录
└── validation.json                   # 保存结果的计数与收敛记录
```

## 数据与约束

| 拟合 | 输入 | 点数 |
|---|---|---:|
| GEp、GMp | Mainz 重分箱截面 | 657 |
| GEp、GMp | World 截面 | 569 |
| GEp、GMp | 极化比值 | 69 |
| GEp、GMp | PRad 截面 | 66 |
| GEn | `GLOBFIT17_gen_feb07.out` | 38 |
| GMn | `GLOBFIT17_gmn_feb07.out` | 33 |
| GMn | `Tritium_GMn_2024.dat` | 10 |

两份 neutron world 表从第一行开始完整读取。GMn world 数据保留 7 组实验归一化参数；GEn 不拟合实验归一化。Tritium 不增加额外归一化参数。

Tritium 文件保存 `Q2, GMn/(mu_n*GD), err_total`，其中

```text
err_total = sqrt(err_uncorrelated^2 + err_correlated^2)
```

本版本按约定将 10 个点作为**独立总误差点**加权；没有构造点间相关协方差。加载时，GMn 中心乘 `mu_n*GD`，误差乘 `abs(mu_n)*GD`。

高 Q² 理论约束保留：GEn 在 Q²=10.5、200 GeV² 各一项，GMn 在 Q²=50、200 GeV² 各一项。低 Q² 信息通过下表中的直接半径约束输入。

## 拟合方法与固定参数

```text
G(Q²) = sum[k=0…kmax] a_k z(Q²)^k
z = (sqrt(tcut+Q²) − sqrt(tcut−t0)) / (sqrt(tcut+Q²) + sqrt(tcut−t0))
```

归一化与四条渐近 sum rules 决定 a₀ 和最高四阶系数，自由 FF 系数数目为 `nmax=kmax−4`。

| 设置 | Proton | Neutron |
|---|---|---|
| kmax | 12 | **10** |
| 自由 FF 系数 | 每项 FF 8 个 | 每项 FF 6 个 |
| t₀ | −0.7 GeV² | −0.7 GeV² |
| tcut | 4mπ²=0.0779191396 GeV² | 同左 |
| Q² 截止 | 1000 GeV² | 1000 GeV² |
| 归一化系数先验宽度 | 5 | 5 |
| 高斯先验覆盖 | 每项 FF 的 a₁…a₁₂ | **a₁…a₆，仅自由系数** |
| 电半径约束 | rE=0.8409±0.0001 fm | rE²=−0.116±0.004 fm² |
| 磁半径约束 | rM=0.851±0.0001 fm | rM=0.870±0.003 fm |
| 优化器 | `scipy.optimize.leastsq` | 同左 |
| ftol | 1e−14 | 1e−14 |

磁形状因子的系数先验宽度按磁矩缩放。上述半径约束同时参与当前中心值和协方差计算。2018 历史曲线用于比较，当前参数以此表和实际代码为准；本仓库没有包含 kmax 扫描、无 Tritium 或 low-Q² 假点试验。

初始 FF 系数从各自 `seeds/` 读取，实验归一化从 1 启动。neutron 的 `.npz` 保存参数、完整协方差、残差和实际初始参数。

## 重新拟合

在仓库根目录运行：

```bash
bash run_all.sh
```

此命令依次重新拟合 proton、GEn、GMn，生成 lookup、同步输入并导出图集，**会覆盖仓库内当前结果**。不需要下载额外实验数据。

仅重做单项拟合及 lookup：

```bash
# 从仓库根目录开始，假定已经建立 .venv
PYTHON="$(pwd)/.venv/bin/python"

(cd proton_fit; FF_PYTHON="$PYTHON" bash fitff; "$PYTHON" run_coverr.py)
(cd neutron_fit; FF_PYTHON="$PYTHON" bash fitff 1; "$PYTHON" run_coverr.py 1)
(cd neutron_fit; FF_PYTHON="$PYTHON" bash fitff 2; "$PYTHON" run_coverr.py 2)

# 根据最新结果同步并画图
bash plot_only.sh
```

## 保存的结果与误差

| 拟合 | 总 χ² | 收敛状态 ier |
|---|---:|---:|
| Proton | 1251.55733085 | 2 |
| GEn | 24.48373917 | 2 |
| GMn | 34.28995024 | 2 |

- `results/` 中主 `.dat` 保存 FF 系数、协方差、sum rules、归一化和拟合诊断。
- `out_*.dat` 是给定 Q² 网格上的 lookup。neutron 的五列为 `Q2_GeV2, z, Gn, dGn, GD`，Gn 和 dGn 是绝对形状因子及正误差。
- `ff_three_sets/plotdata/final/GMn_lookup.dat` 是三列 CSV：`Q2_GeV2, GMn/(mu_n*GD), positive_error`。
- 协方差不乘 reduced χ²。Neutron 误差带直接读取 fit lookup，并除以相应 GD 或 `abs(mu_n)*GD`。
- Proton 绘图保留 `sqrt(abs(old_total² − old_fit² + new_fit²))` 的误差校准。
- 派生量沿用 notebook 的误差传播，不包含不同 FF 之间的协方差；比值分母误差区间含零时，不显示线性传播误差带。

重新拟合的数值可能随 NumPy/SciPy 版本及求解器终止条件略有变化；仓库同时保存了生成当前图集所用的系数和 lookup。

## 绘图约定

当前曲线与误差带使用本仓库 lookup；图中历史比较标为 `2018 fit (PLB)`。World 数据点为紫色，Tritium 为蓝色。PRad 作为截面数据参与 proton 拟合，不在 FF 图中额外构造 PRad 形状因子散点。

`bash plot_only.sh` 会通过 `sync_plot_inputs.py` 同步拟合所用 neutron world 表，确保绘图散点与输入版本一致。合并图集包含 Sachs、Dirac/Pauli 及 flavor-separated 结果，共 34 页，不输出 PNG。

## 相关论文

- Ye, Arrington, Hill and Lee, *Proton and neutron electromagnetic form factors and uncertainties*, Physics Letters B **777** (2018) 8–15. [DOI](https://doi.org/10.1016/j.physletb.2017.11.023)
- Tritium GMn 数据：Physical Review Letters **132** (2024) 162501，Table I. [DOI](https://doi.org/10.1103/PhysRevLett.132.162501)

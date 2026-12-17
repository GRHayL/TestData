# Neutrino interaction fixture provenance

See the [fixture inventory](README.md) for consumers and replay commands.

The constant-density sphere and optically thin gas pairs match TestData
main at `ef06643d18c12b61daee281324f0e19526b09075`. The luminosity pair
was updated together at `f1229ee` for the dilute scattering limit. All
three SLy4 regressions retain the perturbed/unperturbed comparison.

- **A** records a separately executed scientific implementation. The native
  and convention-matched values are identified separately.
- **B** records an independent analytical or numerical calculation.
- **C** records a historical GRHayL regression.

## Generating fixtures

Run the following commands from the TestData root. The generators create
new files in an existing output directory and refuse to overwrite files.
The reference environment used Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1
and mpmath 1.3.0 on Linux x86-64. Changes to numerical libraries can
affect the last bits of the results.

```sh
set -e
out=$(mktemp -d)
export OPENBLAS_NUM_THREADS=1
python3 -B Neutrinos/generate_nucleon_decay_leakage.py "$out"
python3 -B Neutrinos/generate_coherent_midpoints.py "$out"
python3 -B Neutrinos/generate_nc_recoil_warm.py "$out"
```

### Fixed-number scattering

Use the independent kernel adapter from GRHayL
`b69f5c00b9b3d926385014672824380c7c1836d7` and a C++17 compiler.
Set `GRHAYL` to that source tree and `NUX_NURATES_SRC` to the external
`nuX_NuRates/src` directory at `80dbfa9a819a21bd217c6c1ab250346947e921d6`.
The build script verifies the four input headers. The generator reuses
the adapter and moment calculations from `generate_reference.py`.

```sh
neps="$GRHAYL/Unit_Tests/neps_reference"
python3 -B "$neps/build_kernel.py" "$out/neps_reference_kernel.so"
PYTHONPATH="$neps" python3 -B Neutrinos/generate_neps_fixed_number.py "$out"
```

### Comparison records

The following packers use the Python standard library. They require
external CSV inputs. Set `logs` to the directory containing the original
comparison logs. The channel table supplies the input tuples, channel,
reference, quantity, computed value and reference value. Its row order
determines the state order. The two-energy inputs give process, quadrature
order or process index, temperature, degeneracy, amplitude and moments.

| Input | SHA-256 |
| --- | --- |
| `current-review/channels.csv` | `ef829ddda3cb9617c9834c0f175ec7d7b3f36432d570d87e680f7f8e60518529` |
| `cross-code-reference.csv` | `fdb729a6cc8742180603a9c25a3a675fb9a8ebe83b1b7ae6acd1b676e3ae6103` |
| `cross-code-standalone.csv` | `3700a4202ebbdd7e33c21fe46edbb7094ac3476825e8a7f005090c9c589aa7dd` |

```sh
python3 -B Neutrinos/generate_channel_comparisons.py "$logs/current-review/channels.csv" "$out"
python3 -B Neutrinos/generate_two_energy.py "$logs/cross-code-reference.csv" \
  "$logs/cross-code-standalone.csv" "$out/two_energy_comparison.bin"
```

Compare the generated binaries with the fixtures in this directory.

```sh
for file in "$out"/*.bin; do
  cmp "$file" "Neutrinos/${file##*/}"
done
```

## Historical interaction panels

The original paired data are stored under `radiation/` at TestData commit
`ae6164beb1c32ada23338bbf516348356608fef2`. Seven of the nine standalone
fixtures and all three M1-specific interaction fixtures retain the paired
bytes. The NuLib and WeakRates panels use the v3 format described below.
A record consists of packed little-endian IEEE binary64
fields (`d`) and unsigned 64-bit fields (`Q`). The eight ASCII magic
bytes are followed by a little-endian unsigned 64-bit case count. Each
case stores its baseline followed by its perturbation. No padding is used.
The table gives the paired formats in this directory. Historical v2
counts for NuLib and WeakRates are given below.

| File | Magic, layout and case count | Evidence and quantities |
|---|---|---|
| `heavy_nucleus_angular_reference.bin` | `GHLHNA02`, `6d`, 315 | B. Density (g/cm³), heavy mass fraction, mean (A,Z), energy (MeV), transport opacity (cm⁻¹). The reference integrates the point-nucleus differential opacity with weight $1-\cos\theta$. |
| `heavy_nucleus_weakrates_reference.bin` | `GHLHNW03`, `Q10d`, 1,200 | A+B. Number/energy selector (0/1), density, temperature (MeV), heavy mass fraction, mean (A,Z), neutrino degeneracy, exact FD, native WeakRates, matched WeakRates and historical GRHayL transport opacities (cm⁻¹). |
| `alpha_scattering_nulib_reference.bin` | `GHLANL03`, `5d`, 45 | A. Density, alpha mass fraction, energy, and matched and native NuLib transport opacities (cm⁻¹). |
| `nc_recoil_independent.bin` | `GHLNCR02`, `15d`, 5 | B. Temperature, electron-neutrino and electron-antineutrino degeneracies, and 12 dimensionless transport factors in species, number/energy, proton/neutron order. |
| `nrpyleakage_default_interactions_reference.bin` | `GHLNRI02`, `18d`, 1 | C. Temperature followed by six standalone and six combined opacities (species then number/energy in inverse GRHayL length), three geometrized luminosity densities, and signed matter sources (R,Q). The synthetic input has geometric density $10^{-5}$, $Y_e=0.1$, $(\hat\mu,\mu_e,\mu_p,\mu_n)=(5,2,1,6)$ MeV, $(X_n,X_p)=(0.7,0.2)$, unit metric/volume factors, and zero optical depth. |
| `electron_pair_annihilation_reference.bin` | `GHLEPA02`, 22 pairs, `<21dQd` | Forward coefficients and historical microscopic losses. See the field order and temperature scaling below. |
| `alpha_scattering_independent.bin` | `GHLALP02`, `2d`, 1 | B. Density and closed-form point-alpha transport opacity (cm⁻¹). |
| `grey_pair_cold_nurates.bin` | `GHLGPR02`, `5d`, 1 | A+B historical microscopic cold irradiation and forward number scaling. |
| `pair_annihilation_energy_reference.bin` | `GHLPEA02`, `16d`, 2 | A+B historical microscopic evidence. Density, $Y_e,T,\hat\mu,\mu_e$, per-flavor (n,J), peak occupation, width, unblocked inverse number, blocked inverse number and summed energy, forward number and summed energy upper bounds, signed NuRates net number and summed energy. (n) is in cm⁻³, (J) in MeV/cm³. Rate columns add s⁻¹. |

Density is in g/cm³ and energies and chemical potentials are in MeV
unless specified otherwise. Degeneracies, fractions, and occupation moments
described as width or bound are dimensionless. The perturbation factor is
65/64. Coherent opacity scales linearly with the changed density. Recoil
temperature changes are integrated again. The
pre-switch leakage regression changes temperature and reruns the older
library. The LS220 pair cases change incident occupation amplitude and
integrate the two spectra again.

### Nucleon beta decay and inverse decay

| File | Magic, layout and case count | Evidence and quantities |
| --- | --- | --- |
| `nucleon_decay_moment_reference.bin` | `GHLNDM02`, `4dQ4d`, 900 pairs | A+B. Temperature (MeV), signed reaction gap (MeV), electron chemical potential divided by temperature, neutrino degeneracy, mode, analytical number moment, matched NuRates number moment, analytical energy moment, and matched NuRates energy moment. |
| `nucleon_decay_leakage_unperturbed.bin`, `nucleon_decay_leakage_perturbed.bin` | `GHLNDL01`, `11d`, 18 rows per file | B. Lepton sign, positive gap magnitude (MeV), electron chemical potential magnitude (MeV), optical depth, temperature (MeV), geometric density, number opacity, energy opacity, signed lepton source, cooling source, and luminosity. All outputs use GRHayL geometric units. |

The moment file is byte-identical to the `radiation/` file at TestData
revision `ae6164beb1c32ada23338bbf516348356608fef2`. Modes zero, one, and
two select material emission, neutrino-blocked emission, and inverse
absorption. The historical calculation separately integrates the finite
electron-mass phase space and the NuRates crossed beta kernel with matched
constants and thresholds. Both use the historical leakage Fermi–Dirac
normalization for inverse absorption. [Historical comparison provenance](https://github.com/GRHayL/TestData/blob/ae6164beb1c32ada23338bbf516348356608fef2/docs/radiation/PROVENANCE.md)

The split leakage files serve the same regression purpose as the paired
GRHayL flux, reconstruction, and luminosity fixtures. Each perturbed row
changes only density by approximately $\pm10^{-14}$ relative, with signs
alternating by case. This keeps the same decay channel and threshold
classification in both endpoints. Open, exactly at-threshold, and closed
cases are separate rows. The synthetic EOS supplies equal free-nucleon
mass fractions of 1/4 and $Y_e=0.5$. The unperturbed geometric density is
$2^{-15}$. The signed EOS gap is minus the stored sign times the stored
gap magnitude. The electron chemical potential is the stored sign times
the stored chemical potential magnitude. Nucleon phase-space blocking,
the capture energy shift, and other interactions are disabled to isolate
the decay contribution. Charged-lepton and neutrino occupation factors
remain active.

[The decay generator](generate_nucleon_decay_leakage.py) adapts the
calculation from TestData `176ef77` to a caller-supplied output directory.
It integrates both directions at 90
decimal digits, applies the inherited grey Fermi–Dirac normalization and
diffusion prescription, then rounds the final geometric outputs to
binary64. The cold cases include inverse opacities below the binary64
range in cgs and representable in geometric units.

The replay uses the inherited luminosity test's perturbation comparison
and relative roundoff allowance of $1024\epsilon$ for normal values.
Both endpoints also have to agree directly with the independently
generated values. The absolute check for subnormal outputs allows two
binary64 steps and requires a nonzero result whenever the reference is
nonzero. The public regression states use scalar quadrature. The archived
moment panel separately checks the accelerated quadrature against the two
reference calculations with its own accuracy tolerance.

### Coherent comparisons

The angular and grey panels are recoverable from `angular_spectral.csv`
and `code_comparison.csv` in the coherent-scattering campaign at
`b97f1c01757574b25181fbaa9dada8bd52659e91`.
The campaign compiled standalone nuX WeakRates from the recorded nuX
snapshot `80dbfa9a819a21bd217c6c1ab250346947e921d6`. The point-target
model excludes nuclear size and ion correlations. WeakRates uses a
neutron-only charge and total cross section. For common constants and FD
averaging, multiply by $(2/3)[(A-Z-(1-4\sin^2\theta_W)Z)/(A-Z)]^2$
for $A-Z>0$. FD grey number and energy weighting use
$T^2 F_4/F_2$ and $T^2 F_5/F_3$. The standalone replay asserts
the angular result and archived matched comparison within $32u/(1-32u)$
with $u=2^{-53}$, and exact-FD grey agreement to $2.05\times10^{-6}$.
The pinned exact-FD comparison reached 1.8043e-6. The separate midpoint
fixture below samples the interpolation between knots. The replay
tolerance applies to the sampled states in the original panel.

The alpha reference ran the Fortran transport branch of
`nu_scatter_elastic_alpha_total` from NuLib
`c433e59aec523fe5e16b52bd82f044021164ae89` (Evan O’Connor and Christian Ott).
The native constants are $\sigma_0=1.761\times10^{-44}\,\mathrm{cm}^2$,
$m_e=0.510998910$ MeV and $m_b=931.494061\times1.782661758\times10^{-27}$ g.
The matched run uses $1.76\times10^{-44}\,\mathrm{cm}^2$,
(0.5109989499961642) MeV and $1.6605390666\times10^{-24}$ g.
Both use $\sin^2\theta_W=0.23$ and $\sigma_\mathrm{tr}=(2/3)\sigma_\mathrm{total}$,
with $n_\alpha=\rho X_\alpha/(4m_b)$. The archived comparison asserts
matched opacity within $32u/(1-32u)$ and reports a native difference of
about 0.0568%. The recipe and exact source terms are in the
[NuLib source revision](https://github.com/evanoconnor/NuLib/tree/c433e59aec523fe5e16b52bd82f044021164ae89).

### Recoil and the historical leakage regression

The recoil record integrates invariant Sachs (A,B,C) form factors with
the transport angular weight and exact FD weights proportional to
$x^4f(x)$ and $x^5f(x)$, where $x=E/T$. Each factor divides by the
corresponding static-target result. The heavy group averages both weak
magnetism signs at zero degeneracy. The historical fixture threshold is
$3.836\times10^{-5}$ relative.

The historical-leakage driver calls the library at
`7b37b7e70dfb5aa434bce6e6189603a478f340cf` before runtime switches.
Its comparison uses $4096\,\epsilon_{64}$ relative, with exact equality
for zero. This pre-switch revision and comparison are category C.

### Historical pair spectra

The LS220 file stores 2 MeV dilute FD irradiation and a 0.05 MeV cold
60–80 MeV shell at $\rho=10^{13}$ g/cm³ and $Y_e=0.04$.
The independent two-body quadrature and the separately compiled
`PairKernels` driver at the same pinned nuX revision use the massless
isotropic model. Number rates are per member, energy rates sum both members.
The archived standalone replay checks positive inverse rates, forward bounds below 0.1% of inverse
loss, and negative microscopic net rates. It also checks the forward grey
vacancy relation using supplied moments and requires zero annihilation
extinction. Microscopic inverse loss is outside the supported
forward-only model.

### Regeneration and licenses

The archived GRHayL generator revision is
`b2463a33a71728cd3aff7bcc53e6ef120f95aa5b` in the M1 development history.
Use its `Unit_Tests/data_gen/paired_interaction_references.py` with the
historical radiation sources, a separately compiled pre-switch GRHayL
`build/`, and `--nurates-include /path/to/nuX_NuRates/src`. Start from
the pinned binary baselines when regenerating paired endpoints. For
`GHLPEA02`, use `pair_annihilation_energy_reference.py OUTPUT.bin --eos
/path/to/LS220.h5 --nurates-include /path/to/nuX_NuRates/src`. This calls
the separately compiled companion C++ driver and checks integration-order
convergence. A matching LS220 input is
`LS220_234r_136t_50y_analmu_20091212_SVNr26.h5`, SHA-256
`d8c4d4f1315942a663e96fc6452f66d90fc87f283e0ed552c8141d1ddba34c19`.
The [StellarCollapse EOS distribution](https://stellarcollapse.org/equationofstate.html)
is the source for LS220 and the inherited SLy4 regression table.

TestData's [BSD 2-Clause license](../LICENSE) accompanies these numerical
data. NuLib's source notice is
[CC BY-NC-SA 3.0 US](https://github.com/evanoconnor/NuLib/blob/c433e59aec523fe5e16b52bd82f044021164ae89/README).
nuX's source notice is GNU LGPL version 3. No NuLib or nuX implementation
source is distributed with these data. Public access to the exact nuX
revision is currently unresolved. Preserve EOS attribution and consult its
distribution terms before redistributing the tables.

## Coherent-scattering deduplication and grey alpha means

The canonical files use magic `GHLHNW03` (1,200 pairs) and `GHLANL03`
(45 pairs). Version 3 changes the counts and preserves the version-2 field
order and payload of each surviving pair byte for byte. It keeps the first
occurrence of each identical baseline-and-perturbation pair. The alpha
elastic kernel is sign-independent, and the original sign labels gave
identical records. The historical WeakRates companion CSV at TestData
`176ef77:Neutrinos/heavy_nucleus_weakrates_cases.csv` maps all original campaign
case, species and $Y_e$ labels to the retained 1-based pair indices.
Species 0, 1 and 2 denote electron neutrino, electron antineutrino and heavy
group. The binary retains the number/energy selector and all composition
and comparison quantities. The GRHayL reader dispatches v3 explicitly and accepts the v2 paired
and v1 single-endpoint formats at the historical pins.

The offline canonical panel generator checks every campaign record
byte for byte against its historical binary baseline before using its labels.

`alpha_scattering_grey_reference.bin` is category B. Magic `GHLAGY02`,
three pairs, `6d` per endpoint. Fields are density (g/cm³), alpha mass
fraction, temperature (MeV), degeneracy, number mean and energy mean
(cm⁻¹). The point-alpha coefficient uses the matched constants above.
The grey factors are $T^2 F_4/F_2$ and $T^2 F_5/F_3$, computed by an
85-digit polylogarithm and rounded to binary64. Each pair changes density
or degeneracy. Use $2.05\times10^{-6}$ relative for the GRHayL FD-ratio
approximation, the same budget as for the point-heavy grey moments.

## Cold and warm NC recoil

`nc_recoil_cold_reference.bin` is category B. Magic `GHLNCC02`, six
pairs, `15d` in the same field order as `GHLNCR02`. Call the extended
material entry point, including at the 0.01 MeV knot. The original file
continues to exercise the public warm entry point. Pair endpoints vary
temperature or one flavor's degeneracy. The cases cover interpolation below
and above 0.1 MeV, the shared knot with a degeneracy beyond the warm grid,
strong asymmetry and a warm off-grid point.

The invariant cross section uses common nucleon mass 939 MeV, static
vector charges 0.04 and −0.5, axial magnitude 0.625, proton magnetic
moment 2.793 and neutron moment −1.913. With $z=1-\cos\theta$,
$e=E/939$, $r=(1+ez)^{-1}$ and $\tau=e^2rz/2$, the dipole factors
are $(1+4.97\tau)^{-2}$ and $(1+3.53\tau)^{-2}$. The electric neutron
form factor uses the $1+5.6\tau$ Galster denominator. The parity-odd
term changes sign between neutrino and antineutrino. The normalization
divides by the analytic static angular integral for each target.
Independent Gauss–Legendre runs use 80/144 angle nodes, 96/192 energy
nodes per Fermi-split segment and tails ending 75/110 above
$\max(0,\eta)$. The generator requires agreement to $3\times10^{-12}$
relative and records the refined result. Use the original relative tolerance
$3.836\times10^{-5}$ for the interpolated rates. The observed
maximum error over the added panel at GRHayL `3469190` was $1.31\times10^{-7}$.

The offline generator used mpmath 1.3.0, NumPy 2.5.5 and SciPy 1.18.1
with one OpenBLAS thread.

## Independent EOS scattering assembly

`material_scattering_reference.bin` is category B. Header `GHLSCT01`,
two endpoint pairs, packed little-endian `3Q25d`. Each endpoint stores
LS220 Ye, temperature, and density indices, then density (g/cm³),
temperature (MeV), Ye, Xh, Xa, Abar, Zbar, Xn, Xp, heavy number/energy
and alpha number/energy opacities (cm⁻¹), then 12 dimensionless recoil
factors in species, number/energy, proton/neutron order. The first pair
contrasts a heavy-rich state with a dissolved state. The second contrasts
alpha-rich and alpha-poor states. Zero optical depths set all FD
degeneracies to zero. The test extracts free targets from LS220 and supplies
the independently recorded cluster composition to the public API.

StellarCollapse converts density from its native tabulation with
`1.61887093132742e-18` in geometrized units per table density unit.
The panel records the resulting physical density using the NRPyLeakage
conversion `6.175828479261933e17` g/cm³ per geometrized density unit.
The C reader verifies the selected node coordinates and free fractions.

The heavy and alpha means use the point-target charge and exact FD ratios
above at 85 digits. The recoil factors use the two converged quadratures
above. The compiled test compares the coherent on/off increment to the
exact means with the existing sampled 2.05e-6 budget. Recoil assembly is
checked against an independently weighted sum of static public n/p terms
times the reference factors, with the existing 3.836e-5 recoil budget.
The inherited static coefficients keep their FD approximation. No full
inelastic redistribution, ion correlations, or nuclear-size corrections
are represented. This is a material and assembly witness at prescribed
radiation depth.

The offline generator uses the checksum-pinned StellarCollapse table
and the angular integration dependencies above, with h5py 3.16.0.

## Independent EOS blocking and shifted capture assembly

`material_capture_reference.bin` is category B. Header `GHLCCT01`,
two endpoint pairs, packed little-endian `3Q18d`. Each row stores LS220
Ye, T and density indices, followed by density (g/cm³ in NRPyLeakage
units as for the scattering panel), T (MeV), Ye, Xn, Xp, electron
chemical potential, neutron-minus-proton chemical potential, and
the kinetic-corrected signed gap (all three energies in MeV).
The two dimensionless elastic weights are blocked/free in neutron,
proton order. The final eight fields are absolute absorptions in cm⁻¹,
shifted then zero shift, in electron-neutrino then electron-antineutrino
order, number then energy for each flavor. Both pairs change temperature
to its next EOS grid point at fixed density and Ye. The dense pair
has a degenerate neutron population and dilute protons. The lower-density
pair is a dilute elastic blocking control. The radiation has vacuum
optical depth, so the prescribed spectral FD degeneracy is zero.

Kept at the common bare nucleon kinetic mass, the static overlap follows
from the difference of two Fermi distributions divided by their
detailed-balance factor. The elastic ratio is
`1/(1+2*max(eta,0)/3)`. The capture reference integrates the massless
shifted phase polynomial times the FD spectrum over its open energy
window, with number and energy weights x² and x³ and exact FD
normalization. It then applies the scalar model's charged-lepton
vacancy at the number-weighted mean energy. Repeating independently
split integration at 55 and 85 digits must reproduce the same binary64
values. Population and shift expectations have a 1e-12 relative budget.
For the absolute capture comparison, the generator checks two separate
contributions from the published Takahashi FD approximation at the
selected inputs. The log normalized-moment error must be within 0.002,
and the change in the dimensionless representative energy within 0.007.
The derivative of log vacancy with respect to this energy is bounded by
one. The propagated rate allowance exp(0.009)-1 is below the 0.01 replay
limit. The sample does not establish a general FD or closure bound.

The matched SLy4 study at density 6.176e13 g/cm³, T=5 MeV, Ye=0.25
reported electron-neutrino energy absorption of about 0.152 in inverse
code length for representative-energy blocking and 6.074 for
energy-resolved blocking at fixed targets and spectral convention.
This is an applicability witness rather than a replay expectation for
the scalar model. The GRHayL standalone scientific scope discussion
records the neighboring-state results and references.

The offline capture generator uses the scattering panel's verified EOS
and Python dependencies. The expected values are independently generated.

## Independent grey electron-flavor pair moments

`electron_pair_grey_reference.bin` is category B. Magic `GHLPGM02`,
12 pairs, `2Q31d` per endpoint. Read in the following order.

1. Process ID (0 electron–positron annihilation, 1 plasmon decay,
   2 bremsstrahlung) and reciprocal-loss enablement (0 or 1).
2. Density in g/cm³, temperature in MeV, free fractions $X_n,X_p$,
   $\mu_e,\hat\mu$ in MeV, number optical depths for electron neutrinos
   and antineutrinos, number ratios $u_e,u_a=n_s/n_{s,\mathrm{eq}}$,
   energy ratios $w_e,w_a=J_s/J_{s,\mathrm{eq}}$, and maximum occupations.
   A zero maximum-occupation input selects the default vacancy relation.
3. $n_{\rm eq,e},n_{\rm eq,a},J_{\rm eq,e},J_{\rm eq,a}$,
   forward $N,E_e,E_a,E_{\rm total}$, positive inverse losses in
   $N,E_e,E_a$, net $N,E_e,E_a,E_{\rm total}$, and
   $K_e,K_a$. Density moments are in cm⁻³ and MeV/cm³, number
   rates in cm⁻³/s, energy rates in MeV/cm³/s and extinctions in s⁻¹.
   The pair number rate is common to both members.

Each new pair varies a radiation population, occupation bound, channel
veto, temperature, charged-lepton degeneracy, or the amplitude of an
archived LS220 incident spectrum. The last two pairs apply the supported
grey forward model at the four endpoints of `GHLPEA02`, with optical
depth 40 and the archived peaks and material chemistry. Their ratios
are calculated from the archived absolute densities using exact FD
targets. For the other cases the ratios are specified directly. The
ordinary records include a nonzero electron/positron energy split,
unequal incoming populations, one missing partner, reciprocal LTE,
and independent inverse switches. The extreme records include the
annihilation subnormal number witness, the zero-number and nonzero-energy
witness at $\eta_e=801$, and nonzero subnormal plasmon emission and
its LTE cancellation. The reciprocal fields document the broader grey pair
comparison. They are supplemental to the focused standalone tests.

The generator evaluates complete FD integrals by the polylogarithm. It
forms the normalized equilibrium moments $4\pi T^{k+1}F_k/(hc)^3$
for $k=2,3$, then evaluates the massless forward annihilation model
with its grey representative-energy vacancy and opposite member shifts.
The plasmon rate uses the inherited plasma dispersion parameter and
two equilibrium vacancies. Bremsstrahlung uses the inherited
$T^{4.5}\rho^2(X_n^2+X_p^2+(28/3)X_nX_p)$ emission law and
its separate energy coefficient times $T$. All constants and equations
are in the generator. For plasmon and bremsstrahlung, the inverse
number rate is the forward rate times $u_eu_a$, the inverse energy
rate is the member's forward energy times $w_su_{\rm partner}$,
and $K_s$ is the member's forward energy times
$u_{\rm partner}/J_{s,\mathrm{eq}}$. Annihilation has zero inverse
rates and extinction. Energy totals sum both flavors before rounding.

The offline generator uses the historical LS220 pair energy panel and requires identical binary64 results at 65 and 100 decimal
digits. To replay the dimensionless incident state, multiply stored
ratios by the equilibrium targets returned by the coefficient extractor.
Compare those targets separately with the exact FD values. The proposed
tolerances for these sampled states reflect the finite error of the
inherited FD fits: $2.3\times10^{-3}$ relative for equilibrium
targets and $4.2\times10^{-4}$ for normal annihilation rates. For
normal plasmon and bremsstrahlung forward, net and loss terms away from
cancellation, use $4096\epsilon_{64}$. Compare extinctions with
$1.4\times10^{-3}$ relative for the unadjusted API, or the same
roundoff bound after accounting for the fitted $J_{\rm eq}$. These
bounds were checked against the archived GRHayL build. Require exact
zero for structurally absent losses and LTE net rates. Use one minimum
binary64 subnormal of absolute rounding allowance for subnormal fields
and exact endpoint checks for the zero-number/two-and-one-unit energy
case. Derive inverse energy losses as forward minus net on the
subnormal LTE endpoint, where an extinction can round to zero before
multiplication by $J$. Use the independently rounded total energy
with one subnormal unit of rounding allowance when summing rounded
member rates.

The historical LS220 binary and microscopic loss comparison remain
available, independently of this grey validation. The recovered research
generator and its companion driver remain in the offline archive under
the original GRHayL BSD license. The compiled replay reads the frozen
reference values. Real EOS qualification uses an external table.

Nearby-state holdouts reached about 2.27e-3 for equilibrium FD
quantities and 1.36e-3 for extinction. These are sampled approximation
errors. The replay tolerances do not establish universal bounds or
quantify the difference between the grey and energy-resolved physics.

## Historical pair coefficient layout

`electron_pair_annihilation_reference.bin` (`GHLEPA02`, 22 pairs,
`21dQd` per endpoint) restores the exact historical supplied-coefficient
replay. Fields in order are two incident number densities, two incident
energy densities, two equilibrium number densities, two equilibrium
energy densities, the supplied forward number and two energy rates, two
archived grey inverse triplets, a microscopic inverse triplet, the signed
microscopic net number rate, an integer sign-witness flag, and the
witness temperature. Densities use cm⁻³ and MeV/cm³, rates add s⁻¹,
and temperature is MeV. The paired generator holds dimensionless
occupations fixed and uses `T³`, `T⁴`, `T⁸`, and `T⁹` scaling for
the respective density and rate fields at the 65/64 scale change. The
compiled test compares forward passthrough and zero extinction exactly,
checks number and energy scaling, retains the hot-dilute sign control,
and checks the archived energy-ratio-product loss identity to 1e-11.
The microscopic comparison is a historical applicability diagnostic.
The retired grey loss formula supplies no production expectation.

The inherited SLy4 perturbations are roundoff-sensitivity envelopes from
the original generators.

## Campaign inputs

The WeakRates campaign CSV used to recover the source labels has SHA-256
`4c0ddd19d93ec66db54eb0dc75f776b11a07b38ca69b3bd40f658423975279d1`.
The angular campaign CSV has SHA-256
`e592a4cd8e0c4477fb9c46160191371f6290397c6d34f1a58967738c9275e9a2`.
The canonical files preserve those baseline values, and the WeakRates
case map retains the input labels.

For the alpha spectrum, the offline check extracts and separately
compiles the original Fortran routine at the cited public NuLib revision.
It checks both constants profiles and both sign labels.

StellarCollapse advertises CC BY-NC-SA 3.0 US for its EOS conversion code
and distributes the tables separately. Cite Lattimer and Swesty (1991)
for LS220 and retain the attribution supplied with each table. The
upstream download is the acquisition route here. The recorded table
identities do not establish separate redistribution permission.

## M1 interaction panels

These panels retain the paired v2 bytes. The standalone and M1 replays
share the forward pair coefficient and LS220 energy fixtures described
above. Three further panels exercise M1 capture, opacity scaling and
pair occupation.

| Blob | Layout | Historical reference and paired response |
| --- | --- | --- |
| `stimulated_cc_reference.bin` | `GHLSCC02`, 6 pairs, `<Q14d` | T, mu_e/T, F2–F5 at the selected and zero degeneracies, number/energy ratios from FD quadrature and NuRates. At equal free target fractions and zero reaction gap, only mu_e/T increases by 1/8. The fitted reference ratios use the original FD correction and 1e-11 relative gate. |
| `transported_r2_reference.bin` | `GHLTR202`, 9 pairs, `<Q11d` | J, n, reference mean, three input opacities, ratio and four scaled opacities. `generate_transported_r2_reference.py` uses exact rational arithmetic. Only J increases by 65/64. The original 2e-12 comparisons remain meaningful for the archived all-E² model. In the current model only eligible scattering scales. |
| `electron_pair_occupation_reference.bin` | `GHLPEO02`, 2 pairs, `<5d` | Per-flavor n, J, maximum occupation, microscopic gain and loss. Pons l=0 massless quadrature in `electron_pair_occupation_reference.py`. Both flavor populations increase by 65/64 at fixed spectral shape and 2 MeV matter temperature. The dilute supplied bound uses a 32-epsilon tolerance, while the mixed bound preserves the inferred source exactly. |

The electron-capture spectral reference uses the recorded NuRates
revision. The flat-rest occupation panel stores a supplied upper bound on
occupation, which imposes a lower bound on each forward vacancy. M1 infers
vacancy from its own moment closure when that bound is absent. The two
dilute historical endpoints produce a relative difference of about 0.32%
between these conventions. The shared pair-source test covers forward
electron–positron annihilation.

## Additional reference panels

These files use the same little-endian header and field types as the
historical panels unless indicated otherwise.

| File | Magic, count and layout | Reference calculation |
| --- | --- | --- |
| `capture_shift_nurates.bin` | `GHLCSR02`, 2 pairs, `12d` per endpoint | The first eight doubles match the material capture inputs after the grid indices. Four NuRates shifted-to-unshifted ratios follow in electron-neutrino then antineutrino order, number before energy. |
| `nc_recoil_nulib_nurates.bin` | `GHLNCR02`, 5 pairs, `15d` per endpoint | Same field order as the independent recoil file. The NuLib differential numerator uses NuRates form factors and static transport normalization. The energy quadrature was checked at orders 256 and 384. |
| `nc_recoil_warm_independent.bin` | `GHLNCW02`, 1,429 pairs, `15d` per endpoint | Independent angular and spectral integration in the same field order. The panel uses 18 boundary and 1,411 interior states (NumPy seed 17823). The second temperature scales by 65/64 or its reciprocal to stay in range. |
| `coherent_fd_midpoints_reference.bin` | `GHLCFM01`, 2,048 rows, `3d` | Degeneracy, F4/F2 and F5/F3 from direct integration at the midpoints of 1/64-wide cells from −20 to 12. |
| `neps_nulib_reference.bin` | `GHLNES01`, 120 rows, `2Q8d` | Quadrature selector, species, material and radiation inputs, two NuLib rates, fixed-number equilibrium energy and energy source. |
| `neps_fixed_number_reference.bin` | `GHLNFN02`, 9 pairs, `Q7d` per endpoint | Species, temperature, electron degeneracy, number, energy, relaxation rate, drag and equilibrium energy. Each species samples energy ratios 0.9, 1 and 1.1. The second temperature scales by 65/64. The finite triangular integration uses orders 48, 80 and 112 and stores the last result. |

The independent NEPS files for electron neutrinos, electron antineutrinos
and the heavy group use an extended header `<8sQQ` with magic `GHLNEPS2`,
520 pairs and a species index. Each endpoint is `<3Q16d`. GRHayL
`b69f5c00:Unit_Tests/neps_reference/generate_reference.py` integrates
the NuRates kernel at orders 96 and 72 with sampling seed 20261118.
The companion `nulib_check.py` produces the NuLib comparison.

The [M1 transport inventory](../radiation/README.md) includes the
uncompressed instantaneous-source projection fixture. Its 168 pairs
cover 159 quantitative comparisons and nine admissibility and covariance
controls.

## Cross-code comparison panels

These supplemental files store results from specific builds. Three
panels use binary64 inputs followed by consecutive pairs of archived
GRHayL and reference values. Only the reference column provides a
comparison with the external calculation.

- `material_ls220` stores density, temperature, electron fraction,
  neutron-minus-proton and electron chemical potentials and free neutron
  and proton fractions. The 13 comparisons cover four capture moments
  and three scattering species for each of FD, native and matched NuLib.
- `thermal_channels` stores density, temperature, electron fraction and
  electron degeneracy followed by 111 comparisons. These cover scattering,
  thermal emission, opacity, source terms and pair processes. Both panels
  preserve outputs from the M1 comparison at GRHayL `142078c6`.
- `two_energy` stores temperature and electron degeneracy. Six comparisons
  give number and both energy gains at amplitudes 0 and 0.5. Four give
  BRT06 inverse number and energy extinction at amplitudes 0.5 and 1.
  The reference uses 96 nodes after a refinement check against 64 nodes.

The compiled standalone runner continues to use its canonical binary
fixtures. In the binary comparison panels, relative errors use the named reference
quantity unless the column or description specifies gross normalization.

- **Coherent heavy nuclei.** The clean and feature binary panels reproduce the
  1,200 paired cases with GRHayL `41095d950950dd43c7ead0d99482954251f3d7aa`
  and `1959b57267981a44eb28da9b52d99ce96f9fa2b3`, respectively.
  Their matched nuX WeakRates maxima are 1.80 × 10⁻⁶ and 1.33 × 10⁻¹⁵.
  The common independent FD quadrature gives 1.80 × 10⁻⁶ and 0.1486%.
  The endpoint field is 0 for the base and 1 for the perturbed input.
  Opacities are in cm⁻¹. The separate compiled binary fixture keeps its format.
- **Neutral-current recoil.** The bicubic direct-recoil working snapshot
  was compared with NuLib on 1,404 grey-factor evaluations in its matched
  setup. The largest difference was 0.001092% relative. The fixture records
  the producer's mean, 95th percentile and maximum as percentages.
- **Baseline static nucleon blocking.** The fixture contains 93 nonzero
  targets, with NuLib results on the 18 targets from nine LS220 states.
  `B_clean` is the ILEAS factor used on public main and the clean branch.
  `B_susceptibility` is the GRHayL result at `7f9c696d1114e8a45402c31c6d95e8f8582ed20b`.
  `B_ideal_susceptibility` is direct FD quadrature. The clean and
  susceptibility implementations differ from NuLib by at most 20.03%
  and 4.84% across the same LS220 targets. This panel concerns baseline
  scattering physics and a separate susceptibility implementation.
- **Shifted capture.** The EOS-scalar comparison is from GRHayL
  `4b86b666c45e8453e51f3a8fa99db672f0d8eb13`, against bns_nurates
  `22114c7c45685cf142c3e50ee62e8a1098051b40`. The spectral and grey
  tables contain 280 evaluations and 168 pairs on seven packets.
  The grey maximum is 1.074 × 10⁻¹² relative. The separate equal-dispersion
  panel has 48 grey pairs on 12 controlled states and a maximum
  of 3.553 × 10⁻¹⁵.
- **Tabulated electron pairs.** The 549-case fixture records the selected
  tabulated build and its isotropic NuRates reference. The maximum
  forward gain difference is 3.787%. Five packed cases have a
  1.407% maximum forward and 0.348% maximum inverse difference.
  The separate five-case dilute comparison has a 0.136% maximum
  forward difference. These closures are separate from the clean branch.
- **Inverse electron–positron annihilation.** The `GHLPEA01` binary is
  the two-row reference from TestData
  `43eebb63dbdc87a84fc22643baae7abb73e598e6:radiation/pair_annihilation_energy_reference.bin`.
  The fixture records selected results from the standalone API replay in
  GRHayL `65a8746453c1f8c9382158c79de415b6f53a28ce`. To replay that
  revision, copy the versioned binary into a temporary fixture directory
  under the name `pair_annihilation_energy_reference.bin` and use the
  remaining fixtures from its TestData pin. The clean branch uses the
  distinct `GHLPEA02` binary at the canonical path.
- **Thermal pairs and HR98.** The clean-branch thermal table contains
  matched WeakRates comparisons for 15 matter states, two partner
  fractions and two moments per process. Its maxima are
  8.03 × 10⁻⁷ relative for plasmon and 0.912% for bremsstrahlung.
  The experimental HR98 material comparison at `563855e` covers
  474 values. The HR98 FD collision API at `6460273` compares 192
  controls in each of three installed builds against bns_nurates HR98.
  Each collision error uses the corresponding reference gross gain plus
  loss. The maximum is 0.2350%.

### Binary comparison formats

Each comparison file begins with the little-endian header `<8sQ`
(8-byte ASCII magic and unsigned 64-bit record count), followed by that
number of packed records. In the layouts below, `d` is IEEE binary64,
`Q` is an unsigned 64-bit integer, `q` is a signed 64-bit integer and
`Ns` is an `N`-byte ASCII string padded with zeros. Numeric fields are
little-endian and records have no padding. These supplemental panels
use their own formats. The standalone replay binaries and their
readers use the formats listed in the main fixture table.

| File stem before `_comparison.bin` | Magic | Records | Record layout |
| --- | --- | ---: | --- |
| `material_ls220` | `GHLMLS01` | 168 | `<33d` |
| `thermal_channels` | `GHLTHC01` | 144 | `<226d` |
| `two_energy` | `GHLTEC01` | 15 | `<22d` |
| `heavy_nucleus_weakrates_clean` | `GHLHWC01` | 2,400 | `<3Q9d` |
| `heavy_nucleus_weakrates_feature` | `GHLHWF01` | 2,400 | `<3Q9d` |
| `nc_recoil_nulib_bicubic` | `GHLNBR01` | 1 | `<8s3d` |
| `static_nucleon_blocking` | `GHLSNB01` | 93 | `<32sQ8d` |
| `scalar_beta_grey` | `GHLSBG01` | 168 | `<32sQqQ8d` |
| `scalar_beta_spectral` | `GHLSBS01` | 280 | `<32sQqQ6d` |
| `scalar_beta_equal_dispersion` | `GHLSBE01` | 48 | `<QqQ8d` |
| `electron_pair_tabulated` | `GHLEPT01` | 549 | `<8s16s24s24s12d` |
| `electron_pair_tabulated_dilute` | `GHLEPD01` | 5 | `<8s16s24s24s6d` |
| `electron_pair_inverse_65a87464` | `GHLEI601` | 2 | `<dQ6d` |
| `thermal_pair_weakrates` | `GHLTPW01` | 120 | `<2Q6d` |
| `transported_alpha_nulib` | `GHLTNL01` | 15 | `<4d` |
| `hr98_material_moments` | `GHLHMM01` | 474 | `<Q10d` |
| `hr98_fd_collision` | `GHLHFC01` | 576 | `<Q30d` |

Record field order:

- **Heavy nuclei.** One-based pair index, endpoint (0 base, 1 perturbed),
  moment (0 number, 1 energy), density in g/cm³, temperature in MeV,
  heavy mass fraction, mean mass number, mean charge number, neutrino
  degeneracy, GRHayL opacity, matched WeakRates opacity, and independent
  quadrature opacity. Opacities are in cm⁻¹.
- **Bicubic recoil.** Provider name, relative mean, 95th percentile and
  maximum, all in percent.
- **Static blocking.** Case name, target (0 neutron, 1 proton), density in
  g/cm³, temperature in MeV, free target fraction, clean ILEAS factor,
  GRHayL susceptibility factor, ideal quadrature factor, NuRates factor
  and NuLib factor. An absent NuLib result is encoded as a quiet NaN.
- **Scalar beta grey.** Case label, weak-magnetism flag, charge-current sign,
  decay flag, neutrino-to-matter temperature ratio, scalar number and
  energy values, reference number and energy values, maximum relative
  difference, then number and energy reference refinement residuals.
  The equal-dispersion panel begins with a zero-based state index, sign
  and decay flag. Its remaining fields have the same order.
- **Scalar beta spectral.** Case label, weak-magnetism flag, sign, decay
  flag, incident neutrino energy in MeV, two scalar coefficients, two
  reference coefficients in the same order and the gross-relative error.
- **Tabulated pairs.** Group, matter case, radiation spectrum and case family,
  then reference forward and inverse triplets followed by GRHayL forward and
  inverse triplets. Each triplet is number, νe energy and anti-νe energy.
  The dilute panel contains the four labels and the two forward triplets.
  Number rates are in cm⁻³ s⁻¹ and energy rates in MeV cm⁻³ s⁻¹.
- **Inverse pairs.** Matter temperature in MeV, spectral input (0 default,
  1 supplied), GRHayL signed net number and total energy, NuRates signed
  net number and total energy, and quadrature inverse number and total
  energy. Number rates are in cm⁻³ s⁻¹ and energy rates in MeV cm⁻³ s⁻¹.
  The companion `electron_pair_inverse_65a87464_reference.bin` uses its
  original `GHLPEA01` layout.
- **Thermal pairs.** Process (0 plasmon, 1 bremsstrahlung), moment (0 number,
  1 energy), temperature in MeV, electron degeneracy, partner fraction,
  GRHayL opacity, matched WeakRates opacity and absolute relative error.
  Opacities are in cm⁻¹.
- **Transported alpha.** Matter temperature in MeV, transported-to-LTE
  mean-energy ratio, GRHayL material scattering opacity in inverse code
  length, and matched NuLib ratio of transported to material opacity.
  The panel uses three temperatures and five energy ratios, with density
  10¹² g/cm³, electron fraction 0.2, alpha mass fraction 0.1, and zero
  electron-flavor degeneracy. The source arrays are
  `cross-code-dilation.csv` and the `transported_alpha_nulib_ratio`
  series in `cross-code-comparisons.csv`. The reader runs the physical
  M1 coherent-alpha provider and transported-opacity helper.
- **HR98 material.** Profile (0 default, 1 features), temperature in MeV,
  baryon density in fm⁻³, neutron and proton mass fractions, volume
  factor, GRHayL number and energy, reference number and energy, and
  relative error. Number rates are in cm⁻³ s⁻¹ and energy rates in
  MeV cm⁻³ s⁻¹.
- **HR98 FD collision.** Profile (0 default HDF5, 1 features HDF5,
  2 default without HDF5), the five material coordinates above, then
  neutrino temperature ratio and degeneracy and antineutrino temperature
  ratio and degeneracy. The next two nine-value blocks are GRHayL and
  reference results, each in number, νe energy, anti-νe energy order and
  gain, loss, net order within each moment. The final values are the
  gross-normalized reference, routing and species-swap errors.

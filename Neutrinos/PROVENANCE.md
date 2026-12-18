# NRPyLeakage reference data

## SLy4 and the dilute scattering limit

The constant-density sphere and optically thin gas pairs are unchanged
from TestData main at `ef06643d18c12b61daee281324f0e19526b09075`.
The luminosity pair was generated together with the dilute scattering
limit. Use the same physics and SLy4 table for both endpoints. From
the configured GRHayL checkout with its library on the loader path,
run in a clean output directory with the paths set to absolute paths.

```sh
"$GRHAYL/test/unit_test_nrpyleakage_luminosities" "$SLY4" 0
"$GRHAYL/test/unit_test_nrpyleakage_luminosities" "$SLY4" 1
```

The table is `SLy4_3335_rho391_temp163_ye66.h5`. The three legacy
regressions retain their original field order and perturbation tests.

## Interaction layout

Each file starts with one native C `int` row count followed by the
listed number of native binary64 fields per row, with no padding, tag
or trailer. These files were written on a little-endian host with
four-byte ints. Paired families use `_unperturbed.bin` and
`_perturbed.bin`. Row i in each file belongs to the same case.
Single tables use `_output.bin`. Their records include the input state.
Selectors and indices are exact, nonnegative integers in binary64.
The split preserves the supplied endpoint order, including the LS220
capture states. Paired scientific inputs may have finite physical
changes. They retain their own comparisons and tolerances.

| Family | Rows per file | Fields | Integer columns (one-based) | Files |
| --- | ---: | ---: | --- | --- |
| `alpha_scattering` | 1 | 2 | — | pair |
| `alpha_scattering_nulib` | 45 | 5 | — | pair |
| `electron_pair_annihilation` | 22 | 23 | 22 | pair |
| `heavy_nucleus_angular` | 315 | 6 | — | pair |
| `heavy_nucleus_weakrates` | 1200 | 11 | 1 | pair |
| `nucleon_decay_moment` | 900 | 9 | 5 | pair |
| `grey_pair_cold` | 1 | 5 | — | pair |
| `nrpyleakage_default_interactions` | 1 | 18 | — | pair |
| `pair_annihilation_energy` | 2 | 16 | — | pair |
| `nucleon_decay_leakage` | 18 | 11 | — | pair |
| `nc_recoil` | 5 | 15 | — | pair |
| `nc_recoil_cold` | 6 | 15 | — | pair |
| `coherent_fd_midpoints` | 2048 | 3 | — | output |
| `stimulated_cc` | 6 | 15 | 1 | pair |
| `material_ls220` | 168 | 33 | — | output |
| `thermal_channels` | 144 | 226 | — | output |
| `two_energy` | 15 | 22 | — | output |
| `alpha_scattering_grey` | 3 | 6 | — | pair |
| `heavy_nucleus_weakrates_matched` | 2400 | 12 | 1, 2, 3 | output |
| `thermal_pair_weakrates` | 120 | 8 | 1, 2 | output |
| `material_capture` | 2 | 21 | 1, 2, 3 | pair |
| `electron_pair_grey` | 12 | 33 | 1, 2 | pair |
| `nc_recoil_warm` | 1429 | 15 | — | pair |

## Quantities and independent calculations

- **A** records a separately executed scientific implementation. The native
  and convention-matched values are identified separately.
- **B** records an independent analytical or numerical calculation.
- **C** records a historical GRHayL regression.

Unless indicated otherwise density is in g/cm³, energies and chemical
potentials in MeV, opacities in cm⁻¹ and degeneracies dimensionless.
The historical default interactions are a regression of pre-switch
GRHayL evaluated again at the second temperature. The generator
`unit_test_data_legacy_leakage.c` reproduces both records when linked
against GRHayL main at `64743595b6c2294ffd8416e12fdcfbf0971101fd`.

| Family | Columns and origin |
| --- | --- |
| `heavy_nucleus_angular` | B. Density (g/cm³), heavy mass fraction, mean (A,Z), energy (MeV), transport opacity (cm⁻¹). The reference integrates the point-nucleus differential opacity with weight $1-\cos\theta$. |
| `heavy_nucleus_weakrates` | A+B. Number/energy selector (0/1), density, temperature (MeV), heavy mass fraction, mean (A,Z), neutrino degeneracy, exact FD, native WeakRates, matched WeakRates and historical GRHayL transport opacities (cm⁻¹). |
| `alpha_scattering_nulib` | A. Density, alpha mass fraction, energy, and matched and native NuLib transport opacities (cm⁻¹). |
| `nc_recoil` | B. Temperature, electron-neutrino and electron-antineutrino degeneracies, and 12 dimensionless transport factors in species, number/energy, proton/neutron order. |
| `nrpyleakage_default_interactions` | C. Temperature followed by six standalone and six combined opacities (species then number/energy in inverse GRHayL length), three geometrized luminosity densities, and signed matter sources (R,Q). The synthetic input has geometric density $10^{-5}$, $Y_e=0.1$, $(\hat\mu,\mu_e,\mu_p,\mu_n)=(5,2,1,6)$ MeV, $(X_n,X_p)=(0.7,0.2)$, unit metric/volume factors, and zero optical depth. |
| `electron_pair_annihilation` | Forward coefficients and historical microscopic losses. See the field order and temperature scaling below. |
| `alpha_scattering` | B. Density and closed-form point-alpha transport opacity (cm⁻¹). |
| `grey_pair_cold` | Temperature, incident number density, energy density, spectral width and microscopic energy loss for the cold irradiation witness. |
| `pair_annihilation_energy` | A+B historical microscopic evidence. Density, $Y_e,T,\hat\mu,\mu_e$, per-flavor (n,J), peak occupation, width, unblocked inverse number, blocked inverse number and summed energy, forward number and summed energy upper bounds, signed NuRates net number and summed energy. (n) is in cm⁻³, (J) in MeV/cm³. Rate columns add s⁻¹. |
| `nucleon_decay_moment` | A+B. Temperature (MeV), signed reaction gap (MeV), electron chemical potential divided by temperature, neutrino degeneracy, mode, analytical number moment, matched NuRates number moment, analytical energy moment, and matched NuRates energy moment. |
| `nucleon_decay_leakage` | B. Lepton sign, positive gap magnitude (MeV), electron chemical potential magnitude (MeV), optical depth, temperature (MeV), geometric density, number opacity, energy opacity, signed lepton source, cooling source, and luminosity. All outputs use GRHayL geometric units. |
| `stimulated_cc` | Species selector, T, mu_e/T, F2–F5 at the selected and zero degeneracies, number/energy ratios from FD quadrature and NuRates. At equal free target fractions and zero reaction gap, only mu_e/T increases by 1/8. The fitted reference ratios use the original FD correction and 1e-11 relative gate. |
| `nc_recoil_warm` | Independent angular and spectral integration in the same field order as nc_recoil. The panel uses 18 boundary and 1,411 interior states (NumPy seed 17823). The second temperature scales by 65/64 or its reciprocal to stay in range. |
| `coherent_fd_midpoints` | Degeneracy, F4/F2 and F5/F3 from direct integration at the midpoints of 1/64-wide cells from −20 to 12. |

### Endpoint transformations

For the heavy-nucleus angular and WeakRates pairs and the NuLib alpha
pairs, multiply density and all opacity columns by 65/64. Leave
composition, energy, degeneracy and moment selectors unchanged. The
point-alpha control uses a mass fraction of 0.4 and unit energy.

The cold irradiation columns scale with powers 1, 3, 4, 0 and 9 of
65/64, respectively. In the supplied annihilation panel the eight
incident and equilibrium moments scale with powers (3, 3, 4, 4) twice.
Each of the four rate triplets scales with powers (8, 9, 9). The net
number rate uses 8. Keep the sign flag fixed and scale temperature by
65/64. The default interaction panel evaluates temperatures 3 and
3 × 65/64 MeV separately.

### Coherent scattering

The heavy-nucleus and NuLib alpha tables keep the first occurrence of
each distinct endpoint pair. Species and sign labels yielding identical
pairs do not create additional rows. The angular and grey checks used
the coherent-scattering campaign's angular_spectral.csv and
code_comparison.csv.

The campaign used WeakRates and NuRates from the recorded
[jaykalinani/nuX](https://github.com/jaykalinani/nuX) snapshot `80dbfa9a819a21bd217c6c1ab250346947e921d6`. The point-target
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

The grey alpha panel stores density, mass fraction, temperature,
degeneracy, number mean and energy mean. The matched point-alpha
coefficient uses the same constants as the matched spectrum. Multiply
by the grey FD weights above, evaluated with 85-digit polylogarithms.

### Recoil

The recoil record integrates invariant Sachs (A,B,C) form factors with
the transport angular weight and exact FD weights proportional to
$x^4f(x)$ and $x^5f(x)$, where $x=E/T$. Each factor divides by the
corresponding static-target result. The heavy group averages both weak
magnetism signs at zero degeneracy. The historical fixture threshold is
$3.836\times10^{-5}$ relative.

The cold extension spans the 0.01 MeV knot and both sides of the 0.1 MeV
boundary. Each pair varies temperature or one degeneracy.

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
$\max(0,\eta)$. The generator requires agreement to $3\times10^{-12}$ relative and records the refined result.

### Decay

The moment modes 0, 1 and 2 select emission, blocked emission and
inverse absorption. Integrate the finite electron-mass phase space and
the matched NuRates crossed beta kernel independently. Both use the
historical leakage FD normalization for inverse absorption.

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

Integrate both directions at 90 decimal digits, apply the grey FD
normalization and diffusion prescription, and round the geometric
results to binary64 after unit conversion.

### Pair spectra and coefficients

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

The supplied annihilation coefficients preserve the historical replay.
Fields in order are two incident number densities, two incident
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

The grey electron-pair endpoints store the following columns.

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

### LS220 capture and independent NuRates ratios

Each `material_capture` row starts with the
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

The following four original NuRates records are keyed by the first
three columns of `material_capture`. The eight state values are identical
to columns 4–11 of the corresponding material row. Each ratio divides
shifted by unshifted absorption for the same species and moment.
NuRates uses massless phase space in `AbsOpacitySingleLep` and evaluates
the charged-lepton vacancy at the representative energy. The common
fixed target factor cancels. Values are listed in round-trip precision.

```text
iYe iT iRho rho T Ye Xn Xp mu_e mu_hat gap nue_N nue_E anue_N anue_E
6 80 179 9705812881146.643 4.049555984576888 0.09806122448979593 0.595232665772101 0.0015079442743861303 49.65146140425053 28.288179088003925 2.812578681800853 2.0630911268691983 1.945534685330726 0.6988764308444416 0.7491403988230013
6 81 179 9705812881146.643 4.365158322401661 0.09806122448979593 0.6140602705411436 0.0029733321909398563 49.47926942092786 27.377374148832466 2.8525808993945425 1.9738470308021765 1.8672683477481276 0.7146200102427637 0.7626802958068968
20 71 125 9422288067.695648 2.060981408113139 0.2452040816326531 0.7505224985149361 0.2409306617802402 4.859616097049106 3.6379979515193384 1.2946887478910991 1.362386587885186 1.291360807516636 0.7242975060377962 0.7709432761102402
20 72 125 9422288067.695648 2.2216040919558138 0.2452040816326531 0.7535167392876624 0.24392490253592883 4.572901439713064 3.801898226077615 1.2947289353948195 1.3278995277214947 1.263166583324374 0.7421385640008022 0.7861716450123278
```

### Single comparison tables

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
  thermal emission, opacity, source terms and pair processes.
- `two_energy` stores temperature and electron degeneracy. Six comparisons
  give number and both energy gains at amplitudes 0 and 0.5. Four give
  BRT06 inverse number and energy extinction at amplitudes 0.5 and 1.
  The reference uses 96 nodes after a refinement check against 64 nodes.
- **Heavy nuclei.** One-based pair index, endpoint (0 base, 1 perturbed),
  moment (0 number, 1 energy), density in g/cm³, temperature in MeV,
  heavy mass fraction, mean mass number, mean charge number, neutrino
  degeneracy, GRHayL opacity, matched WeakRates opacity, and independent
  quadrature opacity. Opacities are in cm⁻¹.
- **Thermal pairs.** Process (0 plasmon, 1 bremsstrahlung), moment (0 number,
  1 energy), temperature in MeV, electron degeneracy, partner fraction,
  GRHayL opacity, matched WeakRates opacity and absolute relative error.
  Opacities are in cm⁻¹.

### Regeneration inputs and availability

The generator sources are in GRHayL `Unit_Tests/data_gen/nrpyleakage/`.
Run from the GRHayL root after building the HDF5-enabled leakage library
and luminosity test. Use the same output directory for dependent steps.
The commands use a Linux shared-library build. The historical input sets
are separate from the files required to run the tests.
The numerical runs used one OpenBLAS thread, NumPy 2.5.5, SciPy 1.18.1,
mpmath 1.3.0 and h5py 3.16.0. Compilers are required for C, C++17 and
Fortran. Set the following paths to local copies of the source inputs.

| Variable | Input |
| --- | --- |
| `LEGACY` | GRHayL main at the revision above, configured with HDF5 and built with `make grhayl` |
| `NULIB` | NuLib checkout at the revision above |
| `NURATES` | nuX_NuRates/src containing kernel_pair.hpp and formulas_beta_iso.hpp |
| `LS220` | LS220 table named below |
| `SLY4` | Absolute path to the SLy4 table named above |
| `COHERENT` | Directory containing angular_spectral.csv and code_comparison.csv |
| `PAIRS` | Blocked electron-pair replay directory (validation/reference/replay/data) with reference_channels_raw.log and model_comparison.csv, 22 blocked electron-flavor states |
| `DECAY` | Decay campaign physics_grey.csv with paired number and energy rows |

```sh
set -e
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export LD_LIBRARY_PATH="$PWD/build/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
g="$PWD/Unit_Tests/data_gen/nrpyleakage"
out=$(mktemp -d)
GRHAYL=$PWD
(cd "$out" && "$GRHAYL/test/unit_test_nrpyleakage_luminosities" "$SLY4" 0)
cc -std=c11 -I"$LEGACY/build/include/ghl" -I"$LEGACY/GRHayL/include" \
  "$g/unit_test_data_legacy_leakage.c" -L"$LEGACY/build/lib" -lghl -lm -o "$out/legacy"
(cd "$out" && LD_LIBRARY_PATH="$LEGACY/build/lib" ./legacy)
python3 "$g/nulib_alpha.py" "$NULIB" "$out"
python3 "$g/campaign.py" "$COHERENT" "$PAIRS" "$out"
python3 "$g/beta.py" "$DECAY" "$out" --nurates-include "$NURATES" --legacy-build "$LEGACY/build"
python3 "$g/generate_nucleon_decay_leakage.py" "$out"
python3 "$g/generate_coherent_midpoints.py" "$out"
python3 "$g/scattering.py" "$out"
python3 "$g/generate_nc_recoil_warm.py" "$out"
python3 "$g/material_capture.py" "$LS220" "$out"
python3 "$g/pair_annihilation_energy_reference.py" "$out" --eos "$LS220" --nurates-include "$NURATES"
python3 "$g/pairs.py" "$out" "$out"
cc -std=c11 -O2 -fPIC -shared -Ibuild/include/ghl -IGRHayL/include \
  -IGRHayL/Neutrinos/NRPyLeakage "$g/unit_test_data_matched.c" \
  -Lbuild/lib -lghl -lm -o "$out/matched.so"
python3 "$g/matched.py" "$out/matched.so" "$out"
c++ -std=c++17 -O2 -fPIC -shared -I"$NURATES" "$g/two_energy.cpp" -o "$out/two.so"
python3 "$g/two_energy.py" "$out/matched.so" "$out/two.so" "$out"
```

### Reconstruction without the coherent or decay campaign CSVs

In a fresh run, replace the campaign and beta commands above with these
three commands. The first uses LS220 node coordinates and the legacy
Takahashi fits. The last performs direct quadrature at both endpoints
on the original 900-state grid. These alternatives passed the original
tests. Maximum relative differences from the archive were 2.62e-15 for
the grey heavy-nucleus pair and 4.46e-12 for the decay moments.

```sh
python3 "$g/coherent.py" "$LS220" "$LEGACY/build" "$out"
python3 "$g/campaign.py" "$PAIRS" "$out"
python3 "$g/beta.py" "$out" --nurates-include "$NURATES" --legacy-build "$LEGACY/build"
```

### Numerical agreement and remaining inputs

The primary recipe reproduced 35 files byte for byte using the historical
inputs. It reconstructed five more numerically. All archived records remain
unchanged. Differences below are observations from the replay environment,
not new tolerances.

| Reconstructed file or family | Maximum relative difference |
| --- | ---: |
| `nc_recoil_unperturbed` | 2.76e-16 |
| `stimulated_cc_unperturbed` | 8.78e-15 |
| `heavy_nucleus_weakrates_matched_output` | 1.64e-15 |
| `thermal_pair_weakrates_output` | 2.14e-15 for the opacities, 2.63e-9 for their stored relative difference |
| `two_energy_output` | 1.49e-13 |

The matched generator evaluates the GRHayL columns with the current
library. It separately reconstructs the WeakRates conventions from the
point-nucleus charge and thermal emissivity equations. It uses only the
state columns of the heavy-nucleus pair, with independent FD integration.
This reconstruction does not rerun the original WeakRates executable.
The two-energy generator integrates the NuRates pair and BRT06 kernels
over both dimensionless energies from 0 to 60 at orders 64 and 96.
The upper bound is inferred from agreement with the archived results.
The original two-energy CSVs are optional for this calculation.

Two archived tables, `material_ls220_output.bin` and
`thermal_channels_output.bin`, still require the original channel log.
The following command only packs existing observations. The original
log has no verified public location. Both tables are exercised by the
HDF5 channel replay.

```sh
python3 "$g/generate_channel_comparisons.py" "$logs/current-review/channels.csv" "$out"
```

The independent midpoint calculation integrates F2 through F5 at
each listed degeneracy. Warm recoil uses NumPy seed 17823 and the
angular and energy quadrature above with 128 and 160 nodes for the
warm sweep. For the LS220 spectrum the companion NuRates driver
requires the exact equation of state and kernel headers.

A matching LS220 input is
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

The exact nuX headers and the blocked electron-pair campaign inputs were
available locally for verification. No public copy of those inputs was
verified. The blocked replay supplies the electron-pair annihilation and
cold irradiation pairs. NuRates supplies the decay, stimulated capture,
annihilation energy and two-energy comparisons. The grey electron-pair
generator also uses the annihilation energy pair. The original coherent
and decay campaign tables are optional when using the reconstruction
commands. Consumers of the archived fixtures do not need these inputs.

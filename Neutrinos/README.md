# Neutrino reference fixtures

The inherited NRPyLeakage sphere, luminosity and optically thin gas fixtures
retain their original paths for the SLy4 regressions. The panels below check
the standalone interactions and M1 material and source interfaces. See
[provenance and binary layouts](PROVENANCE.md) for reference providers,
comparison conventions and regeneration inputs.

## SLy4 regressions

| Unperturbed | Perturbed |
| --- | --- |
| `nrpyleakage_constant_density_sphere_unperturbed.bin` | `nrpyleakage_constant_density_sphere_perturbed.bin` |
| `nrpyleakage_luminosities_unperturbed.bin` | `nrpyleakage_luminosities_perturbed.bin` |
| `nrpyleakage_optically_thin_gas_unperturbed.bin` | `nrpyleakage_optically_thin_gas_perturbed.bin` |

## Standalone NRPyLeakage replay

| Fixture | Quantity checked |
| --- | --- |
| `alpha_scattering_independent.bin` | Absolute point-alpha transport opacity from a closed-form calculation. |
| `alpha_scattering_nulib_reference.bin` | Point-alpha spectral opacity from native and convention-matched NuLib (v3). |
| `heavy_nucleus_angular_reference.bin` | Point-nucleus transport opacity from angular integration. |
| `heavy_nucleus_weakrates_reference.bin` | Grey nucleus means from the exact Fermi–Dirac integral and native and convention-matched WeakRates (v3). |
| `nc_recoil_independent.bin` | Neutral-current transport correction factors from independent angular and spectral quadrature. |
| `nrpyleakage_default_interactions_reference.bin` | Opacities and source terms from historical GRHayL before the runtime switches. |
| `electron_pair_annihilation_reference.bin` | Forward pair number and energy rates with archived supplied coefficients, also used by M1. |
| `pair_annihilation_energy_reference.bin` | LS220 irradiation and independent microscopic pair bounds, also used by M1. |
| `grey_pair_cold_nurates.bin` | Cold irradiation and forward pair number scaling. |
| `nucleon_decay_moment_reference.bin` | Paired independent and matched NuRates moments for beta decay and inverse decay in both electron flavors. |
| `nucleon_decay_leakage_unperturbed.bin`, `nucleon_decay_leakage_perturbed.bin` | Roundoff-scale public leakage regression pairs with independently computed opacities, matter sources and luminosities, including threshold and subnormal diffusion cases. |

The v3 NuLib and WeakRates files retain one copy of each identical
baseline–perturbation pair. See the [historical case map](PROVENANCE.md#coherent-scattering-deduplication-and-grey-alpha-means)
for the original WeakRates labels.

## M1 replay

| Fixture | Quantity checked |
| --- | --- |
| `stimulated_cc_reference.bin` | Charged-current spectral ratios and reconstructed matter exchange. |
| `transported_r2_reference.bin` | Mean-energy response and selective scattering-opacity scaling. |
| `electron_pair_occupation_reference.bin` | Historical supplied occupation bounds and the M1 inferred-vacancy comparison. |
| `neps_nue_independent.bin`, `neps_anue_independent.bin`, `neps_nux_independent.bin` | Independent neutrino–electron and positron scattering (NEPS) rates, equilibrium targets and energy exchange for three species groups. |
| `neps_nulib_reference.bin` | Native and extended NuLib quadratures for NEPS. |
| `neps_fixed_number_reference.bin` | Energy exchange below, at and above equilibrium at fixed neutrino number. |

The [M1 transport fixtures](../radiation/README.md) have a separate replay.

## Supplemental verification

These files support additional kernel checks and comparisons. Some store
outputs of historical or experimental models. The [provenance](PROVENANCE.md)
identifies the reference calculation for each panel.

| Fixture | Quantity checked |
| --- | --- |
| `alpha_scattering_grey_reference.bin` | Absolute grey number and energy means at prescribed degeneracies. |
| `nc_recoil_cold_reference.bin` | Recoil interpolation at cold knots and on both sides of the warm-table boundary. |
| `material_scattering_reference.bin` | Assembled LS220 scattering with coherent and recoil contributions. |
| `material_capture_reference.bin` | Static blocking and shifted and zero-shift capture in matched LS220 states. |
| `electron_pair_grey_reference.bin` | Grey equilibrium moments, emission and reciprocal terms where supported. |
| `capture_shift_nurates.bin` | NuRates shifted-to-unshifted absorption ratios at the four LS220 capture states. |
| `nc_recoil_nulib_nurates.bin` | NuLib transport integrand with NuRates form factors. |
| `nc_recoil_warm_independent.bin` | Independent warm recoil quadrature at 1,429 temperature pairs. |
| `coherent_fd_midpoints_reference.bin` | Exact Fermi–Dirac moment ratios at 2,048 interpolation midpoints. |

### Cross-code comparisons

| Fixture | Quantity checked |
| --- | --- |
| `material_ls220_comparison.bin` | Capture and scattering at 168 LS220 states. |
| `thermal_channels_comparison.bin` | Scattering, emission, absorption and pair processes at 144 thermal states. |
| `two_energy_comparison.bin` | Pair gains and inverse extinction at 15 states. |
| `heavy_nucleus_weakrates_clean_comparison.bin`, `heavy_nucleus_weakrates_feature_comparison.bin` | Matched WeakRates replay and independent quadrature for each coherent-scattering implementation. |
| `nc_recoil_nulib_bicubic_comparison.bin` | Matched NuLib comparison for the bicubic direct-recoil build. |
| `static_nucleon_blocking_comparison.bin` | Baseline scattering targets and ideal-gas susceptibility, compared with NuLib, NuRates and direct quadrature. |
| `scalar_beta_grey_comparison.bin`, `scalar_beta_spectral_comparison.bin`, `scalar_beta_equal_dispersion_comparison.bin` | Experimental EOS-scalar response compared with bns_nurates. |
| `electron_pair_tabulated_comparison.bin`, `electron_pair_tabulated_dilute_comparison.bin` | Current tabulated closure and the dilute stress subset compared with NuRates. |
| `electron_pair_inverse_65a87464_reference.bin`, `electron_pair_inverse_65a87464_comparison.bin` | Version-specific LS220 inverse-annihilation references and selected replay results. |
| `thermal_pair_weakrates_comparison.bin` | Standalone and M1 thermal-pair opacities against matched WeakRates at the prescribed matter and partner states. |
| `transported_alpha_nulib_comparison.bin` | M1 coherent-alpha transport opacity ratios against the matched NuLib reference. |
| `hr98_material_moments_comparison.bin`, `hr98_fd_collision_comparison.bin` | Experimental HR98 spontaneous moments and two-partner collision rates against bns_nurates. |

The [comparison provenance and binary layouts](PROVENANCE.md#cross-code-comparison-panels)
identify the source revision or build and the record format for each panel.

## Fixture generation

The [generation instructions](PROVENANCE.md#generating-fixtures) cover
eight binaries. The decay, coherent, recoil and fixed-number generators
compute reference values. The channel and two-energy generators pack
external calculations into the formats used by the C tests. Running the
tests with the supplied binaries does not require regenerating them.

## Local replay

From a GRHayL checkout built with HDF5 and neutral-current recoil enabled,
set the path to this directory and the library search path.

```sh
export NEUTRINO_FIXTURE_DIR="$(realpath ../TestData/Neutrinos)"
export LD_LIBRARY_PATH="$PWD/build/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
```

On `nrpyleakage-interactions-clean`, run the focused tests and the
supplemental tests with the corresponding channel readers.

```sh
bash .github/run_nrpyleakage_tests.sh enabled enabled
./test/unit_test_nrpyleakage_archived_kernels "$NEUTRINO_FIXTURE_DIR" --comparisons
./test/unit_test_nrpyleakage_archived_kernels "$NEUTRINO_FIXTURE_DIR" --channels
./test/unit_test_nrpyleakage_nc_recoil "$NEUTRINO_FIXTURE_DIR/nc_recoil_independent.bin" \
  "$NEUTRINO_FIXTURE_DIR/nc_recoil_cold_reference.bin" \
  "$NEUTRINO_FIXTURE_DIR/nc_recoil_warm_independent.bin"
```

On `m1-radiation-pr` at `b69f5c00`, run
`bash Unit_Tests/run_neutrino_reference_replays.sh` from the built tree.
The separate fixed-number fixture requires a version of
`unit_test_m1_archived_interactions` with the `--fixed-number` option.
That revision does not include the option.

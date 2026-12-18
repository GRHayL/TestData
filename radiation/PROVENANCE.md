# Radiation M1 reference fixtures

THC_M1 supplied the closure and comoving moments, instantaneous source,
covariant stress-energy, Rusanov flux, four-point transport and optically
thick scalar comparisons. THC_M1 is by David Radice and is distributed
under GPL-3.0-or-later. This repository carries numerical reference data
under the [TestData license](../LICENSE).

## THC_M1 streams

The 13 streams listed in GRHayL's `.github/prepare_m1_fixtures.sh`
are the raw numerical outputs used by the diffusion, seeded invariant,
Rusanov and four-point transport tests.

The original campaign ran the THC_M1 closure and face-flux routines,
the direct stress-energy assembly, the instantaneous source calculation,
the transport sweep and the optically thick scalar helper. The transport
exporter retained distinct input pairs. The separate varying-controls
stream was excluded because no test consumes it. The original source
snapshots, input receipts and exporter are unavailable publicly. The
retained streams support replay, but a clean public checkout cannot
regenerate them independently. Their records preserve the case and pair
identifiers, sensitivity windows, normalization and status fields that
the M1 reader validates.

## Binary layout

Each raw THC_M1 stream begins with the eight bytes `M1THCMB1`, followed by
length-prefixed `operation` and `policy` strings and the record count. Integers
are unsigned 64-bit little-endian values. Strings contain a byte length followed
by that many bytes, without a terminator. Vectors contain an element count
followed by IEEE 754 binary64 values in little-endian order.

Each record contains, in order:

1. Strings: `case_id`, `pair_id`, `origin`, `seed_id`, `family`, `perturbation`.
2. Integers: `sensitivity_start`, `sensitivity_count`.
3. Vectors: `baseline_input`, `perturbed_input`, `baseline_output`,
   `perturbed_output`, `normalization`.
4. Integers: `baseline_available`, `perturbed_available`, `baseline_status`,
   `perturbed_status`, `baseline_reference_status`, `perturbed_reference_status`.

There is no padding or trailing data. The layout is implemented by GRHayL's
`Unit_Tests/m1_helpers/m1_thcm1_fixture_utils.c`.

## Comparison policies

The readers evaluate the baseline and perturbed endpoints. Strict flux and
stress-energy records use a relative tolerance of 2e-12 with a propagated
response allowance. A zero sensitivity count identifies an identical-input
control. The pointwise closure and source fixtures also carry controls for
admissibility, fallback, or covariance. In the instantaneous-source fixture,
prescribed coefficients isolate the source projection from the evaluation
of microphysics rates.

## M1 interaction inputs

These six files use the independent interaction readers in GRHayL #112.
They are separate from the THC_M1 streams above.

- `transported_r2_reference.bin` contains nine paired records (GHLTR202,
  Q11d). The original exact-rational calculation varies J by 65/64,
  holding n, the reference mean and three input opacities fixed. The
  remaining values are the ratio and four scaled opacities.
- `electron_pair_occupation_reference.bin` contains two pairs (GHLPEO02,
  5d). The massless Pons l=0 quadrature gives occupation, microscopic
  gain and loss for per-flavor n and J. Both populations increase by
  65/64 at fixed spectral shape and matter temperature 2 MeV.
- `transported_alpha_nulib_comparison.bin` contains 15 rows (GHLTNL01,
  4d) from the transported alpha comparison against
  [NuLib](https://github.com/evanoconnor/NuLib/tree/c433e59aec523fe5e16b52bd82f044021164ae89).
  The fields are temperature (MeV), transported-to-LTE mean-energy
  ratio, material opacity in inverse code length and the matched NuLib
  transported-to-material opacity ratio. The original dilation and
  comparison CSVs used three temperatures and five energy ratios at density 10¹² g/cm³, Ye 0.2, alpha fraction
  0.1 and zero electron-flavor degeneracy. The historical CSVs remain unavailable.
- `neps_{nue,anue,nux}_independent.bin` are independent scattering
  panels. GRHayL's `Unit_Tests/neps_reference/build_and_run.sh` with
  `NEPS_REGENERATE=1` and the corresponding `NEPS_FLAVOR` uses the
  independent quadrature in `generate_reference.py`. The external
  nuX_NuRates headers at 80dbfa9a819a21bd217c6c1ab250346947e921d6
  require separate access. See the harness README for dependencies.


## Regenerating the six interaction panels

Run from the GRHayL M1 root with an HDF5-enabled library in build/lib.
The commands use a little-endian Linux build and Python with NumPy and
SciPy. Use a fresh directory so the published fixtures remain untouched.

```sh
set -e
out=$(mktemp -d)
g=Unit_Tests/data_gen/m1
export LD_LIBRARY_PATH="$PWD/build/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
python3 "$g/generate_transported_r2_reference.py" "$out/transported_r2_reference.bin"
OPENBLAS_NUM_THREADS=1 python3 "$g/electron_pair_occupation_reference.py" \
  "$out/electron_pair_occupation_reference.bin"
cc -std=c99 -O2 -Ibuild/include/ghl -IGRHayL/include -IGRHayL/Radiation/Neutrinos \
  "$g/unit_test_data_transported_alpha.c" -Lbuild/lib -lghl -lm -o "$out/alpha"
(cd "$out" && ./alpha)
```

The first two outputs reproduced the archived bytes. The alpha driver
evaluates the GRHayL material provider and independently applies quadratic
energy scaling to the point-alpha cross section. This reconstructs the
comparison without rerunning NuLib. All material values matched exactly.
Two ratios differed from the NuLib records by at most 4.45e-16 relative.
The original NuLib records are retained.

For the three scattering panels set `NUX_NURATES_SRC` to the
`nuX_NuRates/src` directory of the snapshot above. The upstream
[nuX repository](https://github.com/jaykalinani/nuX) and exact headers
could not be verified as publicly accessible. The harness uses C++17
and writes the binary and replay results under each flavor directory.

```sh
export NUX_NURATES_SRC
for species in nue anue nux; do
  NEPS_REGENERATE=1 NEPS_FLAVOR="$species" NEPS_BUILD="$out/$species" \
    bash Unit_Tests/neps_reference/build_and_run.sh
done
```

All three scattering panels reproduced the original bytes with the local
headers. Normal replay of the archived files requires no external headers.

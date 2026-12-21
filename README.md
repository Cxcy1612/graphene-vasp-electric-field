# Graphene under an external electric field

Python listings from Appendix A of Tianchao Xu's final year report, *Simulate the change in electronic properties of graphene under an external electric field*.

| File | Report pages | Purpose |
| --- | --- | --- |
| [gen_vasp_scf.py](gen_vasp_scf.py) | 59–60 | Set up and run self-consistent field calculations with ASE and VASP. |
| [gen_vasp_opt.py](gen_vasp_opt.py) | 60 | Write CELLCAR and run structural relaxation. |
| [gen_vasp_scf_field.py](gen_vasp_scf_field.py) | 61 | Apply an electric field supplied as the first command-line argument. |
| [plot-band-vasp.py](plot-band-vasp.py) | 62 | Read BAND.dat and KLABELS and save band-plot-vasp.png. |

## Scope

The report supplies eight screenshots for the four listings. The transcription joins overlapping screenshots and normalizes whitespace and indentation. The original source files were not embedded, so byte-for-byte identity cannot be established. The computational parameters, commented options and plotting limits are retained as shown.

Page 24 also mentions `vasp_band.sh`, `vasp_band_field.sh` and `vasp_band_plot.sh`. Their source does not appear in the report. This archive excludes the full PDF, structure files, VASP binaries, pseudopotentials and calculation results.

## Before running

- The calculation scripts include site-specific MPI, executable and pseudopotential paths. Configure them for your own licensed installation before use. The legacy Python 2.7 interpreter line conflicts with Python 3 f-strings in the scripts. Use a compatible Python 3 environment with ASE and NumPy. Plotting requires Matplotlib and NumPy.
- Run calculations in a separate working directory. The scripts scan CIF files, create directories and launch VASP. Both SCF scripts read CONTCAR and then replace the structure object with a second read of the CIF. Verify that choice before using the scripts for new calculations.
- The plotting script preserves the report's Gamma label string. Recent Python versions may warn about its backslash escape.
- Verification covers Python syntax and inspection of the transcribed settings. No production calculations or scientific results were reproduced.

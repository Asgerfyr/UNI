# Presenting Miniprojekt C – Part 2

One block per objective. Each block: **what to show** (figure/output from `miniprojekt_c_part2.ipynb`), **what to say**, **takeaway**.

Opening (30 s): *A seismogram mixes P-waves (high frequency, small), S-waves (low frequency, large) and noise. We use digital filters to isolate each wave type and measure when it arrives. The filter must not shift the signal in time, otherwise the arrival time is wrong.*

Show first: Section 1 plot (synthetic and real signal with P/S marked). Say that the synthetic signal has known arrival times (P = 200 s, S = 260 s), so errors can be measured exactly, and the real signal (Tohoku) is compared with theoretical TauP arrivals.

---

## Objective 1 – Design and apply FIR and IIR filters, experimenting with cut-offs and orders

**Show**
- Section 2: FIR magnitude response for N = 51 / 151 / 501.
- Section 3: IIR magnitude response for order 1 / 2 / 4 / 6.
- Section 6 plot: raw signal vs P-band and S-band output.

**Say**
- Two pass-bands: P = 0.3–1.5 Hz, S = 0.03–0.25 Hz, chosen from where the energy of each wave type lies.
- FIR designed by hand with the frequency-sampling method (NumPy only): sample the ideal band-pass at f_k = k·fs/N, inverse transform, Hamming window.
- IIR: Butterworth, implemented as second-order sections for numerical stability.
- Experiments: longer FIR → steeper edges but more delay and computation. Higher IIR order → steeper skirts but more phase distortion.

**Takeaway:** Both filter types isolate the bands. FIR needs hundreds of taps (501 for the low S-band); IIR needs 8 poles.

---

## Objective 2 – Compare h(n), H(m) and group delay

**Show**
- Section 4: the 2×2 h(n) plot, then the magnitude + phase plot of H(m).
- Section 5: group-delay plot (FIR constant vs IIR curves).

**Say**
- FIR h(n) is symmetric around tap M = (N−1)/2 → linear phase → straight-line phase → **constant** delay of M samples, removed exactly by centring the output.
- IIR h(n) rings and decays (infinite); phase is curved → delay depends on frequency.
- Numbers: the P-band IIR has an in-band delay of 0.5–2.7 s; the S-band IIR has 2.8–24.9 s (mean 4.6 s). The delay is largest near the band edges.

**Takeaway:** The IIR distorts the waveform in time, especially for the low-frequency S-band. This is what will matter for arrival times (Objective 5).

---

## Objective 3 – Filtering by spectral multiplication (DFT)

**Show**
- Section 6: the two printed errors and the filtered-signal plot.

**Say**
- y = IDFT{ X(m) · H(m) }.
- The DFT length must be ≥ Lx + N − 1 (zero-padding), otherwise the result is circular convolution and wraps around.
- Verification: zero-padded DFT vs time-domain convolution differ by ~1e-15 (identical). Without zero-padding the error is ≈ 0.49, so the result is wrong.
- The linear-phase delay M is removed by shifting the result.

**Takeaway:** DFT filtering equals FIR convolution if done correctly; it is faster for long signals.

---

## Objective 4 – Signal-flow graph and difference equation of one IIR filter

**Show**
- Section 7: the printed b, a coefficients, the difference equation and the direct-form-II drawing.

**Say**
- Chosen filter: Butterworth order 1 band-pass (S-band) = one biquad.
- H(z) = (b0 + b1 z⁻¹ + b2 z⁻²) / (1 + a1 z⁻¹ + a2 z⁻²) with b = [0.122, 0, −0.122], a = [1, −1.745, 0.756].
- Difference equation: y[n] = 0.122 x[n] − 0.122 x[n−2] + 1.745 y[n−1] − 0.756 y[n−2].
- In the graph: two delays, feedback branches (−a1, −a2) make it IIR, feed-forward branches (b0, b1, b2) form the output.
- Verification: implementing the equation sample by sample matches `lfilter` (error ~1e-14).

**Takeaway:** The graph, the equation and the code are three views of the same filter.

---

## Objective 5 – How well do the filters isolate P and S, and how does the filter choice affect arrival times?

**Show**
- Section 8: the pick-error table and the P-band / S-band output plot around the true arrivals.

**Say**
- Picker: STA/LTA (3 s / 30 s windows, threshold 3). P is picked on the P-band output, S on the S-band output.
- Results from the last run (pick error in seconds; the picker itself adds a small bias, so compare filters with each other):

| Case | Filter | P error | S error |
|---|---|---|---|
| Synthetic | FIR | 2.8 | 0.4 |
| Synthetic | IIR causal | 2.6 | 2.6 |
| Synthetic | IIR zero-phase | 1.8 | 0.2 |
| Synthetic | unfiltered | no pick | 0.8 |
| Real (Tohoku) | FIR | −8.6 | −0.8 |
| Real (Tohoku) | IIR causal | 1.6 | **13.0** |
| Real (Tohoku) | IIR zero-phase | −0.8 | −0.6 |
| Real (Tohoku) | unfiltered | 21.4 | −0.2 |

- Filtering is what makes the P pick possible: unfiltered, it is 21 s off on the real data (and misses on the synthetic one) because noise and the larger S-wave energy mask the small P onset.
- The causal IIR gives a 13 s S error on real data: this is the large group delay at low frequencies (Objective 2) showing up in the measurement.
- FIR and zero-phase IIR give the smallest S errors (< 1 s).

**Takeaway / recommendation:** use linear-phase FIR (or zero-phase IIR offline) when accurate S–P timing matters; a low-order causal IIR only where latency and cost matter, accepting a timing error.

---

## Closing (30 s)
Summary in one line per objective, then the recommendation above. Mention the limits honestly:
- The pass-bands and picker threshold were set by hand, not optimised.
- Theoretical arrival times are model values (iasp91), not manual picks.
- One real event was evaluated; results on other events may differ.

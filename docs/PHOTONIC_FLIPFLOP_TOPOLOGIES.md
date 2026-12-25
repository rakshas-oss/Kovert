# Photonic flip-flop and optical memory topology candidates

> **Plain-language guide:** SR means set-reset, DFF is a D-type flip-flop, MZI is a Mach–Zehnder interferometer, and PCM is phase-change material. Candidate designs are not experimentally validated devices. See the [glossary of abbreviations and terms](GLOSSARY.md).

Status: **proposed architecture study**. These alternatives decompose the dual-mode photonic flip-flop concept into distinct physical state mechanisms and the support circuits required for useful storage. None is a validated device design.

![Photonic memory candidates, supporting system layers and evidence gates](images/photonic-memory-engineering-overview.svg)

*Figure 1. Four candidate state mechanisms are compared with the circuit-level support stack and the evidence required before making performance claims. All blocks are conceptual.*

## 1. Design question

A photonic logic gate is not automatically a memory element. A flip-flop needs at least two distinguishable states, a mechanism that retains the selected state after the write stimulus ends, controlled state transitions, and a readout that does not destroy or ambiguously load the state.

Keep six functions separate in the topology:

1. **State mechanism:** the physical source of bistability or non-volatility.
2. **Write path:** SET/RESET or data/enable conditioning.
3. **Hold/feedback path:** state retention and regeneration.
4. **Clocking:** edge/phase distribution and isolation between stages.
5. **Readout:** state discrimination, fan-out, and electrical conversion if required.
6. **Supervision:** bias, thermal control, calibration, fault detection, and safe disable.

A pair of coupled passive ring resonators alone does not establish bistability. The design must identify the nonlinearity, gain/loss balance, feedback path, or material-state mechanism that creates and retains two states.

## 2. Candidate state mechanisms

### A — Nonlinear coupled-resonator SR latch

Two coupled resonant elements use a characterized nonlinear response and explicit cross-coupled feedback. SET and RESET perturb the differential state; the loop must regenerate and retain the selected state after the pulse ends.

Required proof: a coupled-mode or state-space model showing two stable operating points over a stated parameter range, switching thresholds, hysteresis, recovery, noise margin, and stability under component variation. If optical gain is required, account for its noise, power, and integration cost.

### B — Interferometric feedback latch

A Mach-Zehnder interferometer (MZI) or related interferometric element provides a controllable transfer function inside a closed optical feedback loop. A nonlinear phase shifter, saturable element, gain section, or other explicitly identified mechanism must create the multiple stable states.

This option separates phase control from state readout, but feedback delay, phase drift, polarization sensitivity, and loss can undermine retention. Specify whether the loop is fully optical or uses optoelectronic regeneration.

### C — Phase-change photonic memory cell

A phase-change material (PCM) element couples to a ring resonator or interferometer. Its material state changes the optical response and can encode a retained state without continuous optical feedback.

This is a non-volatile photonic memory candidate, not automatically a volatile SR latch or edge-triggered flip-flop. Characterize write energy and pulse conditions, retention, endurance, drift, read disturb, state distributions, and thermal crosstalk. Keep write/verify electronics visible in the system boundary.

### D — Electro-optic hybrid reference

A conventional electronic latch or flip-flop retains state while optical modulators/interconnects provide input, transport, or output. This is not an all-optical flip-flop. It is the practical reference architecture against which an all-optical state mechanism should be compared.

## 3. From SR latch to clocked register

Do not draw a chain of resonators and call it a register until stage semantics are defined. A clocked D flip-flop generally needs two level-sensitive storage phases or an equivalent edge-triggered mechanism, with non-overlap and isolation sufficient to prevent race-through.

For a photonic implementation, specify:
- clock carrier and distribution topology;
- phase relationship, duty cycle, skew, jitter, and non-overlap;
- optical/electrical gating mechanism at each stage;
- state restoration between stages;
- metastability or ambiguous-state analogue and recovery behavior;
- reset initialization and behavior during loss of clock;
- cascade depth and accumulated insertion loss.

A single SR cell, a level-sensitive latch, a master-slave DFF, and a multi-stage register are separate topology records or explicitly linked revisions.

## 4. Supporting circuits and subsystems

| Subsystem | Candidate implementation | Required characterization |
|---|---|---|
| Optical source | laser, comb source, or external carrier | wavelength, linewidth, power stability, coupling |
| Write conditioning | electro-optic modulator, optical gate, pulse shaper | extinction, pulse shape, timing, crosstalk |
| State core | nonlinear resonator, interferometric loop, or PCM cell | state separation, retention, switching thresholds |
| Feedback/regeneration | optical loop, gain section, nonlinear phase shift, receiver-driver path | loop gain, delay, noise, stability |
| Clock distribution | optical clock tree or electrical phase-control network | skew, jitter, phase drift, duty cycle |
| Interstage isolation | gated coupler, buffer, or validated regeneration stage | race-through, leakage, accumulated loss |
| Readout | tap coupler plus photodetector/receiver | tap ratio, detector loading, sensitivity, bandwidth |
| Calibration | wavelength/phase/bias reference and monitor taps | drift, repeatability, recalibration interval |
| Thermal management | heater control, sensors, heat spreader | thermal crosstalk, settling, power, gradients |
| Fault handling | bias monitor, loss-of-lock detector, safe disable | undefined-state detection and recovery |

## 5. Architecture comparison

| Candidate | State retention mechanism | Optical purity | Main uncertainty |
|---|---|---|---|
| Nonlinear coupled resonators | nonlinear bistability plus feedback | potentially all-optical | robust two-state stability and regeneration |
| MZI feedback latch | nonlinear phase response in a feedback loop | optical or optoelectronic | phase stability, loop delay, gain/noise |
| PCM photonic cell | material phase state | optical data path; write may be electrical/thermal | endurance, drift, read disturb, write/verify cost |
| Electro-optic hybrid | electronic latch | hybrid | baseline system cost and fair comparison boundary |

Do not rank these by speed, energy, density, or scalability without comparable models and measurements using the same workload, process assumptions, I/O boundary, and accounting method.

## 6. Verification plan and rejection criteria

1. **Define state variables:** optical field amplitudes/phases, material state, carrier population, temperature, and relevant electrical control state.
2. **Establish stable states:** demonstrate two attractors or two distinguishable non-volatile material states; transient ringing is not bistability.
3. **Sweep operating conditions:** wavelength, input power, bias, temperature, coupling, fabrication variation, and noise.
4. **Measure write/hold/read:** switching probability, retention interval, read error, read disturb, recovery, and initialization.
5. **Test cascades:** stage-to-stage loading, timing, accumulated insertion loss, clock skew, and fan-out.
6. **Compare baselines:** electronic latch, hybrid electro-optic path, and candidate optical state mechanism under equivalent boundaries.
7. **Preserve evidence:** model source/version, parameter provenance, solver settings, raw outputs, calibration, uncertainty, and review.

Reject or redesign a candidate if it cannot show two stable states, if readout collapses the state margin, if cascade loss prevents useful fan-out, if phase/thermal drift defeats retention, or if required feedback/gain materially changes the claimed all-optical system boundary.

## 7. Kovert record requirements

Represent photonic circuits as microcircuit-domain topologies with optical and electrical edges kept distinct. Record:
- resonator/interferometer geometry, material stack, coupling coefficients, and wavelength;
- optical ports, propagation direction, polarization assumptions, and insertion loss;
- nonlinear or phase-change mechanism and its model/evidence reference;
- feedback path, loop delay, gain/noise, and stability domain;
- modulator, detector, driver, clock, reset, and thermal-control interfaces;
- state definition, switching protocol, retention test, and readout threshold;
- model version, process assumptions, tolerances, and evidence status.

Use proposed until a reproducible model exists. Use modeled or simulated only when corresponding artifacts and configurations are attached. Fabrication, measurement, integration, and qualification require their own evidence records.

## 8. Research gates

- [ ] Select one state mechanism and define the system boundary.
- [ ] Build a coupled-mode/nonlinear dynamical model or PCM state model.
- [ ] Identify parameter ranges with two stable and distinguishable states.
- [ ] Quantify switching, hold, and read margins under noise and variation.
- [ ] Model the clocked master/slave arrangement separately from the SR core.
- [ ] Include detector loading, tap loss, thermal crosstalk, and feedback noise.
- [ ] Compare against an electronic and electro-optic hybrid reference.
- [ ] Add synthetic Kovert topology records and negative schema fixtures.
- [ ] Do not publish performance claims before comparable evidence exists.

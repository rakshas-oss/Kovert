# Hardware topology: microcircuits, nanocircuits, and atomtronics

> **Plain-language guide:** IC means integrated circuit, MEMS means tiny mechanical/electrical systems, and PDK means process design kit. The categories describe candidate designs and their evidence requirements. See the [glossary of abbreviations and terms](GLOSSARY.md).

Status: **architecture and research taxonomy**. This document is a design and
provenance framework, not a claim that every device class or proposed interface
has been fabricated or experimentally demonstrated.

## 1. Purpose and boundaries

Kovert records hardware architectures at multiple physical scales without
collapsing distinct device physics into a single generic "circuit" model.

The registry distinguishes:

1. **Microcircuit topology** — microscale electronic and mixed-signal circuits,
   interconnects, sensors, power domains, and packaged systems.
2. **Nanocircuit topology** — nanoscale devices and interconnects whose behavior
   may depend on quantum confinement, tunnelling, ballistic or quasi-ballistic
   transport, surface/interface effects, molecular structure, or stochasticity.
3. **Atomtronics** — circuits and circuit analogues formed from controlled
   neutral-atom or other ultracold-atom matter waves, where transport and
   circuit elements are implemented through matter-wave guides, junctions,
   reservoirs, barriers, and phase-coherent elements.

These domains can interoperate at the system level, but they are not physically
interchangeable. Atomtronic devices are not simply smaller semiconductor
circuits; nanocircuits are not necessarily scaled-down CMOS; and a microcircuit
controller does not establish that a nanoscale or atomtronic device is integrated.

## 2. Shared topology representation

Represent each design as a typed graph:

- **Nodes:** devices, functional regions, reservoirs, junctions, contacts,
  interfaces, control electrodes, sensors, actuators, and boundary conditions.
- **Edges:** electrical, thermal, optical, mechanical, matter-wave, fluidic,
  magnetic, or control relationships.
- **Ports:** typed interfaces with direction, units, operating range, impedance
  or coupling model, and uncertainty.
- **Domains:** physical scale, material/platform, operating environment, and
  relevant transport regime.
- **Constraints:** geometry, fabrication tolerances, temperature, pressure,
  vacuum, magnetic field, power, timing, coherence, noise, and safety limits.

Every edge must identify its coupling type. Do not silently model a matter-wave
link as an electrical wire or a thermal path as a logical signal.

A topology record should include:
- stable topology ID and revision;
- device and material identities, with source references;
- geometry and dimensional units;
- node/edge/port inventory and typed coupling;
- boundary conditions and operating envelope;
- model assumptions and applicable physical regime;
- fabrication or assembly process and process revision;
- control/readout interfaces;
- simulation, measurement, calibration, and uncertainty records;
- provenance, license, authorship, and integrity metadata.

## 3. Microcircuit topology

Microcircuit records cover conventional integrated circuits, microsystems,
MEMS-adjacent electronics, sensor/actuator interfaces, power delivery, and
heterogeneous packages.

Record at minimum:
- process node and foundry/process revision when publicly available;
- device family, substrate, interconnect stack, and packaging;
- schematic/netlist and layout identifiers or controlled references;
- clock, reset, power, ground, and isolation domains;
- analog, digital, RF, optical, and mixed-signal boundaries;
- parasitic extraction, timing, thermal, and power assumptions;
- reliability, electromigration, ESD, latch-up, and qualification evidence
  where applicable.

Do not infer actual transistor dimensions or manufacturing capability from a
marketing process-node label alone. Preserve foundry PDK and design-IP license
restrictions; do not upload confidential process files into public manifests.

## 4. Nanocircuit topology

Nanocircuit records describe nanoscale electronic, molecular, and hybrid devices.
The physical model must be selected from the demonstrated operating regime;
a classical lumped-element abstraction may be useful for a system interface,
but it must not replace a transport model when quantum or atomistic effects
materially determine device behavior.

### Device and transport classes

Possible classes include:
- nanoscale field-effect and single-electron devices;
- tunnel junctions and resonant-tunnelling structures;
- quantum dots and coupled-dot networks;
- molecular electronics and molecular junctions;
- nanowire, nanotube, and two-dimensional-material devices;
- spintronic, superconducting, and hybrid quantum devices;
- nanoscale sensors and electrochemical interfaces.

This is a taxonomy, not a claim that these classes share one fabrication process
or one universal model.

### Required physical descriptors

Record as relevant:
- characteristic dimensions and distributions, not only nominal dimensions;
- material composition, crystal orientation, defects, interfaces, and contacts;
- temperature and environmental conditions;
- carrier density, mobility, energy scales, and relevant band/level structure;
- contact resistance, tunnel barriers, capacitance, and parasitic coupling;
- bias range, current/voltage limits, noise, hysteresis, and stability;
- whether transport is diffusive, ballistic, coherent, tunnelling-dominated,
  hopping, Coulomb-blockaded, or otherwise characterized.

Do not assign a transport regime solely from device size. Cite the measurement
or validated model that supports the classification.

### Modeling and verification

Choose modeling methods according to the device and evidence: compact models,
drift-diffusion, quantum transport/NEGF, master-equation methods, atomistic
simulation, density-functional methods, or other justified approaches. State
approximations, parameter provenance, convergence criteria, and validity range.

Verification should compare simulation with measured I-V curves, conductance
features, spectra, temperature/bias dependence, noise, and device-to-device
variation as appropriate. Include uncertainty and sample count. A fitted model
is not independent validation if the same observations were used for both
parameter fitting and the claimed test.

## 5. Atomtronics topology

Atomtronics uses controlled atomic matter waves to realize circuit-like
transport and functionality. Its topology should explicitly represent the
matter-wave system rather than translating it prematurely into an electronic
netlist.

### Functional elements

Depending on the experiment, the graph may contain:
- atomic reservoirs and source/drain analogues;
- waveguides, rings, channels, and matter-wave links;
- beam splitters, junctions, barriers, and tunable weak links;
- traps and optical, magnetic, or chip-based potentials;
- phase-sensitive elements and interferometric paths;
- preparation, cooling, loading, manipulation, and readout stages.

These are functional analogies. The physical behavior and governing equations
must be recorded for the actual apparatus.

### Required descriptors

Record:
- atomic species and relevant internal state;
- atom number and density, including uncertainty;
- temperature and degeneracy regime;
- trapping geometry and potential profile;
- interaction regime and interaction parameters;
- dimensionality and confinement;
- phase coherence, coherence length/time, and preparation protocol;
- applied fields, optical potentials, and control waveforms;
- reservoir preparation, transport protocol, and detection method;
- vacuum and environmental conditions;
- calibration, loss, heating, and atom-number evolution.

Where applicable, document whether the system is described by a Gross-Pitaevskii
mean-field model, a many-body treatment, a kinetic model, or another approach.
State the limits of that approximation; do not treat mean-field predictions as
universal for strongly correlated or low-dimensional regimes.

### Atomtronic verification

Report repeatability across runs, atom-number statistics, phase/readout
calibration, loss and heating, background subtraction, and uncertainty.
Separate observed transport from inferred circuit analogies. Distinguish
demonstrated phase-coherent operation from a proposed coherent topology.

## 6. Cross-domain integration

Integration is an explicit interface contract, not a presumption of physical
compatibility.

Typical architecture:
- microcircuits provide timing, sensing, actuation, power conditioning, and
  classical control/readout;
- nanocircuits may provide sensing, switching, computation, or transduction
  where their operating regime and interfaces are characterized;
- atomtronic platforms may require specialized vacuum, optical, magnetic,
  thermal, and precision-control infrastructure;
- software and orchestration layers describe experiments, schedule bounded
  tasks, collect telemetry, and preserve provenance.

Every cross-domain boundary must specify:
- physical signal or coupling;
- conversion/transduction mechanism;
- bandwidth, latency, dynamic range, noise, and calibration;
- isolation and failure behavior;
- environmental and safety constraints;
- whether the interface is built, measured, simulated, or merely proposed.

Do not imply direct atom-to-electron conversion without identifying the actual
readout or transduction mechanism. Do not assume that a control interface makes
the underlying device scalable or manufacturable.

## 7. Software, data, and provenance integration

Kovert is the documentation and provenance layer. It can describe topology
records, model versions, fabrication/experimental runs, datasets, calibration,
and evidence without asserting that Kovert controls laboratory hardware.

Potential ecosystem responsibilities:
- **Kovert:** canonical topology schemas, provenance links, evidence records,
  revision history, QR discovery, and integrity metadata.
- **Stovecoil:** candidate implementation point for bounded discovery,
  telemetry ingestion, and registry promotion workflows, subject to a separately
  reviewed integration design.
- **YuKKi-OS:** optional runtime/orchestration environment for supported control
  and compute workloads; no hardware-control capability is implied by this doc.
- **Overhauled:** optional heterogeneous compute backend for supported
  simulation and analysis tasks; accelerator availability is not assumed.
- **Chaos Engine:** optional scheduling/placement strategy for suitable
  computational workloads; it does not validate physical models or replace
  experimental controls.

Keep the three hardware domains distinct in schema and evidence, while allowing
shared identifiers, graph serialization, versioning, and provenance envelopes.

## 8. Evidence levels and claim discipline

Use explicit evidence status on every topology and capability claim:

- **proposed** — architecture or hypothesis only;
- **modeled** — computational model exists; validation may be absent;
- **simulated** — simulation executed with recorded configuration and outputs;
- **fabricated** — physical device or apparatus fabricated/assembled;
- **measured** — experimental observations recorded with methods and uncertainty;
- **replicated** — independent or repeated replication documented;
- **integrated** — interface to another subsystem demonstrated;
- **qualified** — applicable reliability or application qualification completed.

Evidence levels are not an automatic linear maturity ladder. For example, a
fabricated sample may not have a validated model, and an integrated prototype
may not be qualified.

Every claim should point to a source artifact: paper, dataset, notebook,
simulation input/output, instrument record, layout reference, process record,
or calibration file. Record access restrictions and licenses. Never substitute
a QR code, digest, or repository presence for scientific evidence.

## 9. Suggested schema extension

Use a discriminated platform field rather than one flat device schema:

```json
{
  "topology_id": "stable-id",
  "revision": "0.1.0",
  "platform": {
    "domain": "microcircuit | nanocircuit | atomtronic",
    "subclass": "required platform-specific value",
    "physical_scale": "documented dimensions and units",
    "operating_regime": ["evidence-backed descriptors"]
  },
  "graph": {
    "nodes": [],
    "edges": [],
    "ports": []
  },
  "environment": {},
  "models": [],
  "fabrication_or_preparation": {},
  "control_and_readout": {},
  "evidence": [],
  "provenance": {}
}
```

This is illustrative, not yet a normative JSON Schema. Platform-specific
subschemas should define required fields, units, enumerations, and validation
rules before the format is declared stable.

## 10. Implementation and research gates

- [ ] Define a versioned JSON Schema with domain-specific subschemas.
- [ ] Define SI units, quantity conventions, and uncertainty representation.
- [ ] Add typed edge and port vocabularies for electrical, optical, thermal,
      mechanical, magnetic, and matter-wave coupling.
- [ ] Add example records for one microcircuit, one nanocircuit, and one
      atomtronic apparatus, clearly marked as synthetic examples if not measured.
- [ ] Validate records against schema and reject unsupported domain fields.
- [ ] Add provenance links for models, source papers, fabrication records,
      datasets, and calibration.
- [ ] Define evidence review and contributor approval workflows.
- [ ] Test QR resolution for topology revisions and immutable historical records.
- [ ] Keep private lab, PDK, and personally identifying data out of public records.
- [ ] Only claim implementation, fabrication, measurement, or integration when
      supporting artifacts are available.

## 11. Further reading and standards to verify

Populate a source register with primary literature and current standards before
using this taxonomy for formal scientific claims. Candidate source areas include
semiconductor device physics, quantum transport, molecular electronics,
ultracold-atom matter-wave circuits, atom-chip technology, and precision
measurement. Record exact editions, identifiers, and access dates; this
document intentionally does not invent citations or assert a standards mapping.

## 12. Photonic and electro-optic microcircuit topologies

Photonic circuits belong in the microcircuit domain when they are integrated optical/electrical devices or packaged photonic systems. Preserve optical propagation and coupling as typed optical edges; do not flatten them into generic digital nets.

For optical memory and flip-flop candidates, model these as separate functional blocks:
- state element: nonlinear resonator pair, interferometric feedback element, or phase-change cell;
- write/reset path: optical or electro-optic gates, pulse shaping, and input isolation;
- feedback/regeneration: optical loop, gain section, nonlinear phase response, or optoelectronic receiver/driver;
- clocking: optical/electrical distribution, phase relationship, skew, jitter, and non-overlap;
- readout: tap couplers, photodetectors, receiver thresholds, and fan-out;
- supervision: bias, wavelength/phase calibration, thermal sensing, and fault handling.

A photonic gate is not a memory element unless a retention mechanism is identified. A phase-change cell is a distinct non-volatile memory class, not automatically an SR latch. A passive resonator pair does not establish bistability without a demonstrated nonlinear or feedback mechanism.

Record wavelength, linewidth, polarization assumptions, optical power, coupling coefficients, insertion loss, detector loading, nonlinear model, feedback delay/gain/noise, thermal crosstalk, and operating range. Keep electrical control and optical state paths distinct in the graph.

For clocked storage, model master/slave phases, interstage isolation, race-through prevention, reset behavior, and cascade loss explicitly. Compare all-optical candidates against an electro-optic hybrid reference using matched system boundaries. Do not claim speed, energy, density, or scalability advantages without comparable simulation or measurement evidence.

See [Photonic flip-flop topology candidates](PHOTONIC_FLIPFLOP_TOPOLOGIES.md).

# Kovert reference architecture

> **Plain-language guide:** A topology describes the arrangement of parts; provenance records where information came from. QR is Quick Response code, a locator rather than proof. See the [glossary of abbreviations and terms](GLOSSARY.md).

Status: **proposed software architecture**. This is a design target, not a statement that all services or hardware integrations exist.

## Design objective

Provide one stable way to describe a physical topology and its evidence while preserving the distinct physics of microcircuits, nanocircuits, and atomtronics.

## Structural view

```mermaid
flowchart TB
  subgraph PHYS["Physical domains"]
    M["Microcircuits\nICs · chiplets · package · MEMS"]
    N["Nanocircuits\nquantum · molecular · nanoscale devices"]
    A["Atomtronics\nmatter-wave reservoirs · guides · junctions"]
  end
  subgraph MODEL["Domain-specific model layer"]
    MM["Electrical / thermal / EM / timing"]
    NM["Transport / atomistic / quantum"]
    AM["Mean-field / many-body / kinetic"]
  end
  subgraph K["Kovert shared contract"]
    T["Typed topology graph"]
    P["Provenance + revision ledger"]
    E["Evidence + uncertainty records"]
    S["Schema + validation"]
    I["Integrity: canonical digest + signature"]
    R["Resolver + QR discovery"]
  end
  subgraph CONSUMERS["Consumers and tools"]
    EDA["EDA / lab / simulation tools"]
    REG["Registry and telemetry adapters"]
    HPC["Compute and analysis runtimes"]
    PUB["Research outputs / datasets / DOI records"]
  end
  M --> MM
  N --> NM
  A --> AM
  MM --> T
  NM --> T
  AM --> T
  T <--> S
  T --> P
  MM --> E
  NM --> E
  AM --> E
  E --> P
  P --> I
  P --> R
  R --> PUB
  T --> EDA
  P --> REG
  E --> HPC
```

## Architectural layers

### 1. Domain adapters

Adapters import or export domain-native artifacts without rewriting their semantics:
- microcircuit: netlists, layout references, package maps, test and metrology records;
- nanocircuit: device geometry, material/contact records, transport model inputs, measurement datasets;
- atomtronics: trap/potential geometry, preparation and control sequences, imaging/readout records.

An adapter must record source format, source version, conversion tool/version, conversion time, and any lossy mapping. Never silently discard fields that change physical interpretation.

### 2. Typed topology graph

The shared graph stores stable identities and typed relationships. The domain schema controls allowed node/edge/port combinations. A generic graph edge is not sufficient: every edge has a coupling type, units, direction, and model/evidence reference.

### 3. Evidence ledger

Evidence is a first-class record, not a free-form status label. Each evidence item should identify:
- claim or property being supported;
- evidence class and status;
- artifact URI or controlled locator;
- acquisition or simulation configuration;
- tool/instrument and version;
- calibration and uncertainty;
- sample/run count and selection criteria;
- reviewer and review date where applicable;
- access and license constraints.

### 4. Provenance and integrity

Use immutable revision identifiers and append-only change history. Canonicalize the manifest before hashing. A signature authenticates the manifest relative to a trusted key; it does not certify the underlying physical claim. Record key fingerprint, signature algorithm, key lifecycle, and verification result.

### 5. Resolver and QR

QR codes contain short stable HTTPS resolver URLs. Resolver pages expose the exact record revision, human-readable summary, machine-readable manifest, digest, signature status, and previous revisions. Historical QR routes must not silently resolve to changed content.

## Cross-domain interface contract

A cross-domain connection is represented as an explicit interface object:

| Field | Purpose |
|---|---|
| source_port / target_port | stable endpoint references |
| coupling_type | electrical, optical, magnetic, thermal, mechanical, matter-wave, control, etc. |
| transduction | physical conversion mechanism, if domains differ |
| units_and_convention | dimensional and sign conventions |
| operating_range | valid range and boundary conditions |
| bandwidth_and_latency | temporal limits |
| noise_and_uncertainty | measurement and conversion error |
| calibration | calibration artifact and validity window |
| isolation_and_failure | fail-safe behavior and fault propagation |
| evidence_status | proposed/modelled/simulated/fabricated/measured/integrated |
| provenance | source, version, tool, operator, and timestamps |

A cross-domain connection without a transduction mechanism is invalid when the two sides use different physical carrier types. For example, an atomtronic matter-wave path cannot be connected to a CMOS pin by drawing an edge; the record must describe the measurement or transduction chain.

## Ecosystem boundaries

Potential integration points should remain optional and loosely coupled:

- **Kovert** owns the schemas, topology records, provenance, evidence references, integrity metadata, and resolver contract.
- **Stovecoil** may provide discovery, bounded ingestion, telemetry normalization, and review-gated promotion. It should not become the source of truth for scientific claims merely because it indexes records.
- **YuKKi-OS** may host supported runtime, orchestration, or data collection workloads. A software runtime is not a laboratory safety controller by default.
- **Overhauled** may accelerate supported simulation and analysis. Accelerator execution does not validate the model.
- **Chaos Engine** may schedule computational workloads subject to resource and determinism constraints. Scheduling quality is not evidence of scientific validity.

No integration should require changing YuKKi-OS or other repositories merely to adopt Kovert's file format. Prefer versioned interchange contracts.

## Trust boundaries and failure handling

- Treat imported manifests, datasets, model files, and QR targets as untrusted input.
- Validate schema, size limits, content type, URI policy, and resource counts before parsing or ingestion.
- Keep secrets, signing keys, private lab data, PDKs, and personal information outside public manifests.
- Reject unknown critical schema versions; preserve unknown optional extensions where safe.
- Distinguish missing evidence from negative evidence.
- Preserve raw source artifacts and conversion logs; never overwrite originals.
- Fail closed on signature mismatch, but report "signature verified" separately from "claim scientifically validated".

## Implementation sequence

1. Freeze a versioned shared envelope and domain discriminators.
2. Add domain-specific JSON Schemas and unit/quantity conventions.
3. Add synthetic examples for each domain and negative validation fixtures.
4. Add conversion adapters for public/open formats only.
5. Add evidence artifact and uncertainty models.
6. Add canonicalization, digest, signature verification, and key rotation documentation.
7. Add resolver contract and QR lifecycle.
8. Evaluate against unstructured and generic-graph baselines before claiming utility.

## Photonic memory adapter considerations

Photonic/electro-optic designs are represented as microcircuit-domain records with typed optical and electrical ports. The domain adapter should preserve optical wavelength, polarization, propagation direction, coupling, and insertion-loss metadata; resonator/interferometer geometry and nonlinear or phase-change model references; explicit feedback and regeneration paths; modulator, detector, driver, clock, reset, and thermal-control boundaries; and state definitions, switching protocol, retention/read-disturb evidence, and readout uncertainty.

Do not collapse optical paths into electrical connectivity or treat a software-level logic diagram as a physical netlist. Candidate photonic memory mechanisms and their evidence obligations are detailed in [PHOTONIC_FLIPFLOP_TOPOLOGIES.md](PHOTONIC_FLIPFLOP_TOPOLOGIES.md).

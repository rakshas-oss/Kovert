# Kovert — hardware topology, provenance, and QR discovery

> **Plain-language guide:** This is a research blueprint for recording hardware designs and their supporting evidence, not a validated chip or device. The glossary explains electrical, optical, nanoscale and scientific-publication terminology. See the [glossary of abbreviations and terms](docs/GLOSSARY.md).

Status: **research and architecture blueprint**. Physical implementations, hardware integrations, and experimental results must be supported by evidence records; repository documentation alone does not establish them.

## Purpose

Kovert defines a versioned provenance layer (a record of where information came from and how it changed) for different kinds of hardware research and the Rakshas-OSS ecosystem. A Quick Response (QR) code can point readers to a record but cannot prove it is true. Its central design principle is to **unify description and evidence without flattening different physical domains into one model**.

The hardware scope includes:
- **Microcircuits:** integrated circuits, microsystems, mixed-signal systems, chiplets, packaging, and heterogeneous integration.
- **Nanocircuits:** nanoscale electronic, molecular, tunnel-junction, quantum-confined, and hybrid devices.
- **Atomtronics:** controlled neutral-atom matter-wave circuits, reservoirs, guides, rings, junctions, and interferometric systems.

The research motivation is that these fields face different physical limits but a shared systems problem: topology, models, interfaces, operating conditions, revisions, measurements, and claims are difficult to preserve and audit across tools and teams.

## Start here

- [Related Rakshas-OSS projects and integration boundaries](#ecosystem-boundaries)
- [Research motivation and falsifiable hypotheses](docs/RESEARCH_MOTIVATION.md)
- [Hardware topology taxonomy](docs/HARDWARE_TOPOLOGY.md)
- [Reference architecture and trust boundaries](docs/REFERENCE_ARCHITECTURE.md)
- [Structural topology diagrams](docs/diagrams/DOMAIN_TOPOLOGIES.md)
- [Three-domain provenance overview](docs/images/three-domain-provenance-overview.svg)
- [Photonic flip-flop candidate topologies](docs/images/photonic-flipflop-candidates.svg)
- [Photonic memory engineering overview](docs/images/photonic-memory-engineering-overview.svg)
- [Draft typed topology schema](schemas/topology.schema.json)
- [QR routing and aggregation](docs/QR_AGGREGATION.md)
- [Attribution policy](docs/ATTRIBUTION.md)

## Architectural thesis

Kovert is a **typed topology and provenance contract**, not a physics simulator, electronic design automation (EDA) replacement, laboratory controller, or universal hardware runtime.

Its shared envelope records:
1. identity and revision;
2. domain-specific physical topology and typed coupling;
3. operating conditions and model assumptions;
4. source artifacts, conversion history, and dependencies;
5. evidence, calibration, uncertainty, and review state;
6. integrity metadata and stable discovery routes.

Domain-specific schemas preserve the difference between electrical, nanoscale transport, and matter-wave systems. Cross-domain edges require an explicit physical interface or transduction mechanism.

## Structural overview

```mermaid
flowchart TB
  subgraph D["Physical domains"]
    M["Microcircuits"]
    N["Nanocircuits"]
    A["Atomtronics"]
  end
  subgraph K["Kovert"]
    G["Typed topology graph"]
    S["Domain schemas + validation"]
    P["Provenance + evidence ledger"]
    I["Digest + signature"]
    Q["Resolver + QR"]
  end
  M --> G
  N --> G
  A --> G
  G <--> S
  G --> P
  P --> I --> Q
```

The overview graphic below gives technologists a visual map of the three physical domains and the shared Kovert record path. The common layer standardizes description and evidence; it does not claim that electrical, nanoscale-transport, and matter-wave systems share a physical model.

![Three physical domains and Kovert's shared provenance framework](docs/images/three-domain-provenance-overview.svg)

See the domain diagrams for package-level microcircuit structure, molecular-junction structure, atomtronic ring topology, and the evidence flow.

### Optical flip-flop: candidate circuit columns

The following graphic expands the uploaded dual-mode photonic microcircuit concept into four candidate topology blocks: a bistable SR core, write/reset conditioning, a clocked register chain, and readout/monitoring. These are architecture candidates, not validated device schematics.

![Columnar candidate photonic flip-flop topologies](docs/images/photonic-flipflop-candidates.svg)

The key engineering question is whether the proposed resonator pair can provide two stable, regenerating states with a physically realizable feedback mechanism. The input gates, clock distribution, interstage isolation, tap loss, detector loading, and optical-to-electrical boundaries must be modeled and measured before claiming a working optical flip-flop.

## Ecosystem boundaries

- **Kovert:** schemas, topology records, provenance, evidence references, integrity, and resolver contract.
- **[Stovecoil](https://github.com/rakshas-oss/Stovecoil):** potential implementation point for bounded discovery, telemetry ingestion, and review-gated registry promotion.
- **[YuKKi-OS](https://github.com/rakshas-oss/YuKKi-OS):** optional runtime/orchestration for supported software workloads; not a laboratory safety controller by implication.
- **[Overhauled](https://github.com/rakshas-oss/overhauled):** optional heterogeneous compute for supported simulation and analysis; acceleration does not validate a model.
- **Chaos Engine:** optional scheduling for computational workloads; scheduling behavior is not scientific evidence.

These are proposed integration boundaries, not claims that connectors are implemented. Each repository retains its own release history and license. A shared manifest does not merge ownership or licensing.

## Evidence discipline

Use explicit statuses: `proposed`, `modeled`, `simulated`, `fabricated`, `measured`, `replicated`, `integrated`, and `qualified`. These are not an automatic linear maturity ladder. Every material claim should link to the artifact and method that support it.

A QR code is a locator, not proof of authorship, ownership, correctness, or authenticity. A digest detects change relative to a trusted expected digest; a signature binds a manifest to a signing key but does not prove scientific truth.

## Research publications and DOI preservation

Read the [Rakshas-OSS research abstract](https://github.com/rakshas-oss/YuKKi-OS/blob/main/docs/RESEARCH_ABSTRACT.md) for Kovert’s role in documenting hardware models and their origins and links to the three papers on Zenodo.

These related publications by Aditya Muralidhar provide research context for the Rakshas-OSS ecosystem.

Latest editions (2 January 2027, CC BY 4.0); see [CITATION.cff](CITATION.cff):

- **Research Program, v1.3** — [10.5281/zenodo.25901301](https://doi.org/10.5281/zenodo.25901301) ([all versions](https://doi.org/10.5281/zenodo.25182194)).
- **Architectural Review and Reproducibility Assessment, v1.2** — [10.5281/zenodo.25901346](https://doi.org/10.5281/zenodo.25901346) ([all versions](https://doi.org/10.5281/zenodo.25461149)).
- **The Conductor and the Fault Lines, v1.1** — [10.5281/zenodo.25901357](https://doi.org/10.5281/zenodo.25901357) ([all versions](https://doi.org/10.5281/zenodo.25621516)) (security, QoS and industrial-control boundaries).

Earlier DOI records: [10.5281/zenodo.25617431](https://doi.org/10.5281/zenodo.25617431) (research v1.2), [10.5281/zenodo.25182195](https://doi.org/10.5281/zenodo.25182195) (original research record), [10.5281/zenodo.25617446](https://doi.org/10.5281/zenodo.25617446) (review v1.1), [10.5281/zenodo.25461150](https://doi.org/10.5281/zenodo.25461150) (review v1.0) and [10.5281/zenodo.25621517](https://doi.org/10.5281/zenodo.25621517) (security v1.0). See the [full publication register](https://github.com/rakshas-oss/YuKKi-OS/blob/main/docs/RESEARCH_PUBLICATION.md).

The addenda pin [Kovert source](https://github.com/rakshas-oss/Kovert/commit/a467f5360278b11402534d64e7d6d4e98d329c2f) as a provenance and physical-domain research blueprint, not a fabricated device, laboratory validation, or live integration.

The architectural review is a separate companion report to the research program. The security note discusses the computing ecosystem and hardware trust at a high level. These author-prepared CC BY 4.0 publications provide context for Kovert; they do not publish or validate Kovert's proposed photonic, microcircuit, nanocircuit or atomtronic architectures. Preserve the earlier DOI records and their files independently of any future Kovert-specific manuscript.

## Attribution and third-party materials

Use named individual creators only when attribution is confirmed. Do not infer team membership from commit authorship alone or invent ORCID iDs. Record third-party papers, standards, datasets, datasheets, exact versions, access dates, URLs/DOIs, and license obligations. Human contributors remain responsible for claims, citations, validation, and final approval.

## Data model and QR generation

- Ecosystem manifest: `schemas/manifest.template.json` (contains deliberate unresolved `TBD` values).
- Hardware topology: `schemas/topology.schema.json` (draft schema; not yet a stable standard).
- QR generator: `tools/generate_qr.py` (requires reviewed, stable HTTPS resolver URLs).

Do not publish a final manifest or generate canonical QR codes until the resolver domain, release references, contributor approvals, licenses, and evidence records have been reviewed.

## License

Kovert's original blueprint and code are licensed under **GNU GPL-3.0-or-later**. Third-party materials retain their own licenses and notices. This does not change the licenses of YuKKi-OS, Overhauled, Stovecoil, or other linked projects.

## Release gates

- [ ] Verify research references and full bibliographic metadata.
- [ ] Review domain schemas, units, edge types, and negative validation fixtures.
- [ ] Add public-source examples for all three physical domains; label synthetic data clearly.
- [ ] Confirm canonical resolver domain and immutable revision behavior.
- [ ] Confirm contributor names, roles, and consent.
- [ ] Inventory repository release tags, licenses, and third-party notices.
- [ ] Inspect existing DOI scope and decide whether a separate DOI is required.
- [ ] Implement and test schema validation, canonicalization, signatures, and key rotation.
- [ ] Generate QR codes only after URLs are stable and scan-test them.
- [ ] Publish manifests, digests, signatures, evidence, and attribution statements.

## Research references

- IEEE Electronics Packaging Society, [Heterogeneous Integration Roadmap](https://eps.ieee.org/technology/heterogeneous-integration-roadmap/).
- Jayachandran et al. (2024), [3D integration of 2D electronics](https://www.nature.com/articles/s44287-024-00038-5), *Nature Reviews Electrical Engineering*.
- Amico et al. (2022), [Atomtronic circuits: From many-body physics to quantum technologies](https://doi.org/10.1103/RevModPhys.94.041001), *Reviews of Modern Physics*.
- Su et al. (2016), [Chemical principles of single-molecule electronics](https://www.nature.com/articles/natrevmats20162), *Nature Reviews Materials*.
- [Concepts in the design and engineering of single-molecule electronic devices](https://www.nature.com/articles/s42254-019-0022-x), *Nature Reviews Physics*.
- [Perspective on new implementations of atomtronic circuits](https://iopscience.iop.org/article/10.1088/2058-9565/ad48b2).

## Publication disclaimer

This repository is a research and architecture blueprint. It does not assert that the proposed hardware architecture has been implemented, fabricated, experimentally validated, peer reviewed, or itself deposited under any of these related research DOIs.

## Optical flip-flop and memory topology evolution

The original four-column graphic remains the functional decomposition: bistable core, write/reset conditioning, clocked register chain, and readout/monitoring. The expanded study compares four distinct state mechanisms:

- nonlinear coupled-resonator bistability;
- an interferometric MZI feedback latch;
- a phase-change photonic memory cell;
- an electro-optic hybrid latch as the reference baseline.

[Read the architecture study](docs/PHOTONIC_FLIPFLOP_TOPOLOGIES.md) · [View the state-mechanism comparison](docs/images/photonic-memory-architecture-options.svg) · [View the engineering system overview](docs/images/photonic-memory-engineering-overview.svg)

![Photonic memory candidates, system boundary and evidence gates](docs/images/photonic-memory-engineering-overview.svg)

A phase-change cell is non-volatile memory, not automatically an SR latch; a photonic gate is not memory unless a state-retention mechanism is demonstrated. A passive coupled-resonator pair alone does not prove bistability. The clocked master/slave register is treated separately from the SR core, with phase non-overlap, interstage isolation, regeneration, cascade loss, and reset behavior as explicit design obligations.

These remain candidate topologies. No speed, energy, density, or scalability advantage is claimed without matched models and measurements.

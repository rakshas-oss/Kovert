# Domain topology diagrams

These diagrams are conceptual. They describe structural patterns, not specific fabricated devices or validated experiments.

## Microcircuit: heterogeneous package

```mermaid
flowchart TB
  subgraph PKG["Package / interposer"]
    CPU["Compute die"]
    MEM["Memory stack"]
    IO["I/O or network die"]
    PWR["Power delivery"]
    SENS["Sensor / analog die"]
    TH["Thermal path / heat spreader"]
    CPU <-->|"high-speed die link"| MEM
    CPU <-->|"package fabric"| IO
    SENS -->|"sampled/control interface"| CPU
    PWR --> CPU
    PWR --> MEM
    PWR --> IO
    CPU --> TH
    MEM --> TH
  end
  BOARD["Board / system interface"] <--> PKG
```

Record package geometry, link type, power/ground, thermal paths, clock/reset, test access, and the evidence for each link. This is a functional block diagram; it is not a pin-accurate netlist.

## Nanocircuit: molecular junction

```mermaid
flowchart LR
  EL["Source electrode"] --- AN["Anchor / contact interface"]
  AN --- MOL["Molecular bridge\nenergy levels / orbital structure"]
  MOL --- CAT["Contact interface / anchor"]
  CAT --- ER["Drain electrode"]
  GATE["Gate / electrostatic environment"] -. "coupling" .-> MOL
  ENV["Temperature / bias / environment"] -. "conditions" .-> EL
  ENV -. "conditions" .-> MOL
  MEAS["I-V / conductance / noise / spectroscopy"] --> EL
```

The electrode-contact-molecule-contact-electrode chain is a physical junction model, not a universal nanocircuit. Other device classes require different domain subtypes and transport models.

## Atomtronic: ring interferometer pattern

```mermaid
flowchart LR
  PREP["Preparation / cooling"] --> RES["Atomic reservoir"]
  RES --> J1["Input junction / coupler"]
  J1 --> RING["Matter-wave ring guide"]
  RING --> J2["Output junction / coupler"]
  J2 --> DET["Imaging / phase-sensitive readout"]
  POT["Optical / magnetic potential"] -. "shapes guides and barriers" .-> J1
  POT -.-> RING
  POT -.-> J2
  VAC["Vacuum / environment"] -. "sets operating conditions" .-> RES
```

The graph edges are matter-wave paths and controlled potentials. They are not electrical wires. The actual topology and observable depend on the experimental implementation.

## Shared evidence and provenance flow

```mermaid
flowchart TD
  SRC["Source artifacts\nnetlist · geometry · sequence · paper"] --> AD["Domain adapter"]
  AD --> VAL["Schema + physical type validation"]
  VAL --> TG["Typed topology graph"]
  TG --> MODEL["Model / simulation / experiment"]
  MODEL --> ART["Immutable output artifacts"]
  ART --> EV["Evidence record + uncertainty"]
  EV --> PROV["Provenance revision"]
  PROV --> CAN["Canonicalize + digest"]
  CAN --> SIG["Sign with controlled key"]
  SIG --> RES["Resolver record"]
  RES --> QR["QR locator"]
  QR --> HUMAN["Human-readable record + machine manifest"]
```

## Cross-domain integration boundary

```mermaid
flowchart LR
  MICRO["Microcircuit controller / detector"]
  TRANSDUCE["Explicit transducer\noptical · electrical · magnetic · imaging"]
  NANO["Nanocircuit device"]
  ATOM["Atomtronic apparatus"]
  MICRO <-->|"characterized interface"| TRANSDUCE
  TRANSDUCE <-->|"domain-specific interface"| NANO
  TRANSDUCE <-->|"preparation / readout / control"| ATOM
```

This last diagram is deliberately abstract. A project record must instantiate each interface with the actual physical mechanism, calibration, operating range, noise, latency, and evidence. It must not imply that a single transducer connects all three domains.

## Photonic memory: candidate state mechanisms

The detailed study is maintained in [Photonic flip-flop and optical memory topology candidates](../PHOTONIC_FLIPFLOP_TOPOLOGIES.md). The comparison graphic is [available here](../images/photonic-memory-architecture-options.svg).

The candidate mechanisms are intentionally distinct: nonlinear coupled-resonator bistability with explicit feedback; MZI/interferometric feedback with a nonlinear phase mechanism; phase-change photonic memory with write/verify and read-disturb characterization; and electro-optic hybrid storage as a system reference.

A clocked master/slave register is a separate composition of storage stages, not a synonym for a single SR latch. Its phase non-overlap, interstage isolation, regeneration, reset, and accumulated optical loss must be represented.

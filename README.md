# Rakshas-OSS Provenance & QR Aggregation Blueprint

Status: **Draft blueprint — not yet deposited, DOI-updated, or published**

## Purpose

Establish a versioned provenance layer across the Rakshas-OSS ecosystem:
YuKKi-OS, Overhauled, Stovecoil, Chaos Engine, associated crawler/runtime work,
research outputs, hardware references, and supporting datasets/benchmarks.

The system separates:
1. identity (what resource is this?),
2. attribution (who contributed what?),
3. provenance (what sources, dependencies, evidence, and versions support it?),
4. integrity (has this manifest changed?),
5. discovery (how a QR code resolves to the canonical record).

A QR code is a locator, **not** proof of authorship, ownership, correctness, or authenticity.

## Existing DOI preservation

Existing DOI: https://doi.org/10.5281/zenodo.25182194

Treat this identifier as immutable. Do not silently replace its title, creators,
files, or scholarly scope with the new hardware-architecture manuscript.
First inspect its Zenodo record and compare the proposed material with its
existing scope. If the new manuscript is a distinct scholarly output, create
a separate Zenodo record/DOI and connect the records using accurate DataCite
related-identifier relationships. Never claim a DOI has been updated until
Zenodo confirms the deposit and metadata.

## Scope

- YuKKi-OS: OS/runtime/orchestration source and release evidence.
- Overhauled: heterogeneous execution and accelerator interoperability.
- Stovecoil: discovery, telemetry, and provenance implementation.
- Chaos Engine: scheduling/placement methods and validation.
- Crawler/runtime components: distinct implementations and their own evidence.
- Research: manuscripts, datasets, benchmark protocols, results, and references.
- Hardware/materials: vendor specifications, standards, papers, and experimental evidence.
- Hardware topology: microcircuits, nanocircuits, and atomtronics, with domain-specific physical descriptors and evidence levels.

See [Hardware topology documentation](docs/HARDWARE_TOPOLOGY.md) for the taxonomy, typed topology model, cross-domain integration rules, and research gates.

Keep each repository's release history and licensing separate. A shared ecosystem
manifest links records; it does not merge ownership or licenses.

## Attribution policy

Use named individual creators only when the person has confirmed the attribution.
Use contributors and CRediT roles for team members, with each person's consent
and verified role. Do not infer team membership from commit authorship alone.
Do not invent ORCID iDs. ORCID is currently **not supplied** and remains optional
until the relevant researcher provides and authorizes it.

Record AI assistance transparently where relevant, but do not list an AI system
as a human author or invent human contributions. Human authors remain responsible
for claims, citations, validation, and final approval.

For third-party materials:
- cite the original paper, standard, datasheet, or upstream project;
- record exact version, access date, and URL/DOI;
- preserve license notices and attribution requirements;
- distinguish background technology from original project contribution;
- do not imply endorsement, partnership, or ownership.

## QR hierarchy

Use stable HTTPS resolver URLs under a domain controlled by the project, or
persistent DOI URLs after records exist. Do not mint QR codes against temporary
preview URLs, guessed GitHub paths, or unpublished DOI targets.

Recommended QR classes:
- MASTER: ecosystem landing page and current signed manifest.
- PUBLICATION: one DOI/version record.
- REPOSITORY: repository landing page plus pinned release/commit.
- COMPONENT: a distinct subsystem or research chapter.
- CONTRIBUTOR: public contributor profile, only with consent.
- EVIDENCE: benchmark, dataset, standard, paper, or hardware datasheet.
- VERIFICATION: manifest digest and signature-verification instructions.

Every QR target should resolve to a human-readable page and expose machine-readable
JSON. QR payloads should be short stable URLs, not large embedded JSON blobs.

## Integrity and change control

1. Canonicalize JSON (RFC 8785 JCS recommended) before hashing.
2. Compute SHA-256 over the canonical manifest bytes.
3. Sign the digest using a project-controlled signing key (e.g. Ed25519).
4. Publish the manifest, detached signature, public-key fingerprint, and
   verification instructions together.
5. Keep prior manifests and signatures; never rewrite history.
6. A changed manifest creates a new version and digest.
7. Keep signing keys out of repositories and QR payloads. Provide key rotation
   and revocation procedures.

A hash alone detects change only when the expected hash is trusted. A signature
binds the manifest to a signing key; it does not prove the truth of its claims.

## Data model

See `schemas/manifest.template.json`. All `TBD` values are deliberate unresolved
fields. Do not publish a final manifest until the primary landing URL, repository
release references, contributor approvals, licenses, and evidence references
have been reviewed.

## QR generation

See `tools/generate_qr.py`. It requires explicit resolver URLs in a reviewed
configuration file. It intentionally refuses placeholder values and does not
generate a master QR pointing to the existing DOI unless that DOI is confirmed
to represent the master ecosystem landing page.

## License

Kovert's original blueprint and code are licensed under **GNU GPL-3.0-or-later**.
See `LICENSE`. Third-party materials retain their own licenses and notices.
The ecosystem manifest does not override the individual licenses of YuKKi-OS,
Overhauled, Stovecoil, or other linked projects.

## Release gates

- [ ] Inspect and confirm the existing Zenodo DOI record and scope.
- [ ] Confirm the canonical project-controlled resolver domain.
- [ ] Confirm contributor names, roles, affiliations (if any), and consent.
- [ ] Obtain ORCID iDs only from contributors who choose to provide them.
- [ ] Inventory repository release tags/commits and licenses.
- [ ] Inventory external references and third-party notices.
- [ ] Decide whether the new manuscript is a new DOI record or a version of an existing work.
- [ ] Validate DataCite relatedIdentifier direction and relationType.
- [ ] Generate QR codes only after URLs are stable.
- [ ] Scan-test QR codes on multiple devices and verify HTTPS destinations.
- [ ] Publish manifest, digest, signature, and attribution statement.
- [ ] Archive previous manifest versions.

## Standards and guidance

- ISO/IEC 18004:2024 — QR Code symbology.
- DataCite Metadata Schema — creators, contributors, identifiers, and related works.
- DataCite software citation and versioning guidance.
- CRediT — Contributor Roles Taxonomy.
- ORCID — researcher identifiers (optional; never fabricate).
- SPDX — software component and license identification.
- RFC 8785 — JSON Canonicalization Scheme.
- RFC 8032 — Ed25519 signatures.

## Publication disclaimer

This package is an architecture and governance blueprint. It does not assert that
the proposed hardware architecture has been implemented, experimentally validated,
peer reviewed, or deposited under the supplied DOI.

# QR routing and aggregation specification

> **Plain-language guide:** QR means Quick Response code. URL and URI identify resources; DOI identifies a research object. A locator does not authenticate the evidence. See the [glossary of abbreviations and terms](GLOSSARY.md).

## URL shape (illustrative; do not deploy literally)

`https://<project-controlled-domain>/p/<stable-record-id>`

Optional route namespaces:
- `/m/<manifest-version>` — master manifest
- `/pub/<publication-id>` — publication
- `/repo/<repository-id>/<release-id>` — pinned repository release
- `/component/<component-id>` — component documentation
- `/person/<public-contributor-id>` — consented contributor profile
- `/evidence/<evidence-id>` — source, dataset, benchmark, datasheet
- `/verify/<manifest-digest-prefix>` — verification instructions

The domain and identifiers must be selected by the project maintainers. Do not
encode a temporary GitHub branch URL or an unminted DOI.

## Resolution response

Each resolver page should display:
- resource title and type;
- current version and publication status;
- creator/contributor roles and attribution;
- upstream references and licenses;
- machine-readable manifest link;
- SHA-256 digest and signature status;
- previous versions and change log;
- a clear warning if attribution or evidence remains pending.

## QR design and accessibility

- Use ISO/IEC 18004:2024-compatible QR generation.
- Prefer high error correction for printed material, while testing actual size.
- Keep strong contrast and a quiet zone; do not place logos over finder patterns.
- Print a human-readable short URL beside every code.
- Include a textual identifier and accessible link in digital documents.
- Scan-test every generated image after export.
- QR codes must not contain private contributor information or signing secrets.

## QR classes and lifecycle

A master code points to the current ecosystem manifest landing page. Component
codes point to component records. Historical codes remain valid and resolve to
the exact historical version, not silently to the latest version.

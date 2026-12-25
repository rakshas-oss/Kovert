# Kovert plain-language glossary

Kovert is a research blueprint for describing hardware and the evidence behind its design. A topology is the arrangement and relationships of parts; provenance is the documented history of where the information came from.

Use this page as a reading companion to the technical documentation. Abbreviations are expanded where their names are established. Project-specific wire labels and product names are described by purpose rather than given invented expansions. Terms describe concepts, not a promise that every feature is available or qualified on your machine. Build flags, API names, filenames and protocol identifiers must keep their exact spelling.

## Electronic, photonic and research terminology

| Term | Full name or meaning | In plain language |
| --- | --- | --- |
| **ASIC** | Application-specific integrated circuit | A chip designed for a particular purpose, unlike a general-purpose processor. |
| **CMOS** | Complementary metal-oxide-semiconductor | A widely used technology for building electronic circuits using complementary transistor types. |
| **DFF** | D-type flip-flop | A clocked electronic memory element that captures a data value at a defined clock transition. |
| **EDA** | Electronic design automation | Software tools used to design and analyze electronic circuits. |
| **EM** | Electromagnetic | Related to electric and magnetic fields or their interaction. |
| **ESD** | Electrostatic discharge | A sudden transfer of static electricity that can damage sensitive electronics. |
| **FPGA** | Field-programmable gate array | A chip whose digital logic can be configured after manufacture. |
| **IC** | Integrated circuit | An electronic circuit made on a chip. |
| **IEEE** | Institute of Electrical and Electronics Engineers | An organization that publishes technical standards and research. |
| **IP (design)** | Intellectual property | Protected circuit designs or reusable design blocks. It does not mean Internet Protocol in this hardware context. |
| **ISO / IEC** | International Organization for Standardization / International Electrotechnical Commission | Organizations that publish international standards. Citing a standard does not establish certification. |
| **MEMS** | Microelectromechanical systems | Tiny mechanical and electrical structures made using chip-scale manufacturing. |
| **MZI** | Mach–Zehnder interferometer | An optical device that splits and recombines light paths; it is not by itself a verified memory element. |
| **NEGF** | Non-equilibrium Green's function | A mathematical method used to model quantum transport in very small devices. |
| **ORCID** | Open Researcher and Contributor ID | A persistent identifier for a researcher. Use only a verified identifier with the contributor's permission where appropriate. |
| **PCM** | Phase-change material | A material whose physical state can change its properties and may be used to store information; a candidate design must still be measured. |
| **PDK** | Process design kit | A manufacturer's design rules, models and files for a particular fabrication process. |
| **QR** | Quick Response code | A two-dimensional pattern that points to a record or link. It is not proof that the record is authentic. |
| **RF** | Radio frequency | Electromagnetic waves or signals in the frequency range used for radio communication. |
| **SI** | International System of Units | The standard system of measurement units, such as meters and seconds. |
| **SPICE** | Simulation Program with Integrated Circuit Emphasis | A family of circuit simulation tools. Simulated results are not the same as fabricated-device measurements. |
| **SR** | Set-reset | A basic storage element with controls that set or reset a state; a candidate design still needs evidence of stable memory. |

## Software, identity and publication terms

| Term | Full name or meaning | In plain language |
| --- | --- | --- |
| **OS** | Operating system | The software, such as Linux, Windows or macOS, that manages programs and hardware. |
| **API** | Application programming interface | The agreed functions or messages one program uses to request something from another. |
| **SDK** | Software development kit | Tools and libraries developers use to build something for another platform or service. |
| **CPU** | Central processing unit | The main general-purpose processor that runs ordinary program instructions. |
| **GPU** | Graphics processing unit | A processor designed for many calculations at once; it can handle graphics and some computing tasks. |
| **NPU** | Neural processing unit | A specialized processor for supported machine-learning calculations; not a general substitute for a CPU. |
| **NUMA** | Non-uniform memory access | Some memory is physically closer to particular processor cores, so access costs differ. Choosing nearby memory can help, but a preference is not proof of placement. |
| **JSON** | JavaScript Object Notation | A text format for structured information such as named fields and lists. |
| **URL** | Uniform resource locator | An address that tells a program where to find a resource, such as a web page. |
| **URI** | Uniform resource identifier | A broader form of resource identifier; a URL is one kind of URI. |
| **HTTPS** | HTTP over TLS | Web traffic protected by an encrypted, authenticated transport. Application authorization is still separate. |
| **ID** | Identifier | A label used to distinguish one object or record from another; not proof of identity by itself. |
| **SHA-256 / SHA-512** | Secure Hash Algorithm, 256-bit / 512-bit | A digital fingerprint of data that can help detect changes when checked against a trusted expected value. A hash alone is not a signature. |
| **DOI** | Digital Object Identifier | A durable citation link to a publication or research object. A paper DOI is not a software-release tag. |
| **CC BY 4.0** | Creative Commons Attribution 4.0 International | A license that allows reuse with credit to the creator, subject to its terms. |
| **OSS** | Open-source software | Software whose source is available under a license granting specified rights. |
| **UTC** | Coordinated Universal Time | A global time reference used for release timestamps. |

## Technical ideas in everyday language

| Term | Full name or meaning | In plain language |
| --- | --- | --- |
| **Provenance** | Evidence history | The record of the source, time, version and transformations of data or a claim. |
| **Telemetry / attestation** | Reported measurements / independently verifiable claims | Telemetry describes what was observed or reported. Attestation needs separate trust and verification; one is not proof of the other. |
| **Opt-in / fail closed** | Explicitly enabled / reject when safety checks cannot be met | An optional feature is not enabled automatically. If required policy or verification is absent, the safe default is to refuse the relevant action. |
| **MIT license** | Named permissive software license | A license permitting reuse under its stated terms, separate from research-publication licenses. |
| **GPL** | GNU General Public License | A family of free-software licenses; follow the exact version and terms named by the repository. |

## Reading the documentation

Start with [research motivation](RESEARCH_MOTIVATION.md), [hardware topology](HARDWARE_TOPOLOGY.md) and [QR routing](QR_AGGREGATION.md). A design, model, simulation, fabricated device and independently measured result are different stages of evidence. The proposed photonic, nanoscale and atomtronic designs are not validated merely because their names or diagrams exist.

When adding terminology, spell out its established meaning on first use in explanatory prose, briefly explain why it matters, and link here for detail. Keep command lines, code, protocol fields, and identifiers unchanged.

# Permanent identifier policy

Identifiers are allocated once, never reused, and remain stable if a profile
is corrected or an entity is later determined to be unresolved. No identifier
is allocated merely because a name appears in a filename.

| Prefix | Record type | Example |
|---|---|---|
| `P` | Person | `P000001` |
| `O` | Organisation | `O000001` |
| `L` | Location or property | `L000001` |
| `D` | Document | `D000001` |
| `R` | Relationship | `R000001` |
| `E` | Historical event | `E000001` |
| `C` | Claim | `C000001` |
| `CA` | Case or proceeding | `CA000001` |
| `EV` | Evidence item | `EV000001` |
| `S` | Acquisition/source record | `S000001` |

IDs are not inferred, recycled, or merged. Candidate identities that cannot be
resolved receive an unresolved record with explicit uncertainty and links to
the supporting documents.


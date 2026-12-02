# PHASE 34 RED-TEAM REVIEW

## Main overclaim risks

1. Treating settlement approval in [2022] VSC 153 as proof of abuse, fraud or property-transfer intent.
2. Treating the Kibby civil property judgment as a perjury, abuse or 2020-ownership finding.
3. Treating ABR or aggregator pages as title, corporate-history or proceeds evidence.
4. Counting copies, downloads, excerpts and later registrations as independent sources.
5. Merging people because names, initials, addresses or professional roles look similar.
6. Treating malformed CSV rows or damaged currency strings as numeric evidence.
7. Treating a zero-result archive query as proof that a person, property or record did not exist.
8. Inferring a coordinated scheme from a cluster of unverified leads.

## Controls applied

- The reconciliation keeps court matters separate and states the verified scope for each.
- Identity hypotheses have explicit separator fields and non-merge rules.
- Property rows identify the missing title or instrument needed for each bridge.
- Duplicate-source families are recorded with an independent-count of one.
- Data defects are isolated from substantive findings.
- The findings report includes explicit non-findings and no scheme conclusion.

## Residual risk

The package is a manual reconciliation, not a formal database with foreign keys. Further validation must run before relying on it for automated graph or numeric analysis. Earlier malformed files remain unchanged and should be treated as untrusted structured input.

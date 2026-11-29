# 1. Dependency-free validation, with JSON Schema as documentation

Date: 2026-11-29
Status: accepted

## Context

Records are hand-edited JSON. `jsonschema` is not installed and the project must run with
a stock Python 3.10+ interpreter and no network access. The previous build validated only
the fields it exported, so a malformed private record was invisible.

## Decision

Keep `schemas/record.schema.json` as the human- and tool-readable contract, and implement
the enforcement in `core/validate.py` without third-party packages. The two are changed
together; the schema is not executed by CI. Validation runs on every record, not only the
exported subset, and reports errors separately from warnings.

## Consequences

- A node can install and run OLN with `python3` alone.
- The schema and validator can drift. Mitigation: a test asserts the validator accepts a
  record containing every documented field, and the schema's `required` list matches
  `validate_record`.
- Unknown fields are warnings so a node can extend records without forking shared code,
  but those fields are still never exported until added to the allowlist.

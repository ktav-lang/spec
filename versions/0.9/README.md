# Ktav 0.9 — draft diagnostic specification addendum

This document — `versions/0.9/README.md` — is the normative, unpublished diagnostic addendum for version 0.9, incorporated by reference into the draft contract below. This directory prepares version 0.9.0; it is **not a published release**. The stable and latest published version remains 0.8.1, with no release date for 0.9. Version 0.8 sources, fixtures and metadata remain unchanged.

**Draft contract.** The normative draft contract for 0.9 is the unchanged published [0.8.1 specification](../0.8/spec.md) — with 0.8.1 syntax, semantics, value-inference and canonical output all unchanged — combined with this draft diagnostic addendum (this document) by reference. The [conformance corpus inventory](tests/manifest.json) declares 427 fixtures; that count is manifest-declared and is not locally verified in this draft. 0.9 remains unpublished and draft, with no release date.

## Corpus resolution for 0.9 conformance claims

For a Ktav 0.9 conformance claim, the requirements of published 0.8.1 sections 8.1 ([Parser-conforming](../0.8/spec.md#81-parser-conforming)), 8.2 ([Writer-conforming](../0.8/spec.md#82-writer-conforming)), 8.3 (Round-trip property), 8.4 (Claims) and 8.5 ([Conformance Runner Contract](../0.8/spec.md#85-conformance-runner-contract)) remain applicable unchanged. Every corpus path or reference under `versions/0.8/tests/` that those sections make — including the manifest and the boundary inventory — resolves, for a 0.9 claim, to the corresponding path under `versions/0.9/tests/`. This substitution applies **only** to 0.9 conformance claims; it does not alter 0.8.1 conformance in any way, and 0.8.1 claims continue to use `versions/0.8/tests/` as published.

Resolution of the manifest's normative reference: the `spec.md Sec 8.5` reference in [tests/manifest.json](tests/manifest.json) is read as the published 0.8.1 specification's §8.5 at [`../0.8/spec.md#85-conformance-runner-contract`](../0.8/spec.md#85-conformance-runner-contract), supplemented for 0.9 by the runner requirements of this addendum stated at its local [Fixture schema](#fixture-schema) section. This reading does not alter the published 0.8.1 specification or its §8.5 in any way.

The corpus inventory, count and layout validation of `versions/0.9/tests/` is intended to be performed by the CI command `python scripts/validate_corpus.py versions/0.9/tests --require-unrepresentable --require-boundary --require-manifest` in `.github/workflows/corpus-validate.yml`. This draft does not claim that any such run has occurred.

## Migration from 0.8.1

Version 0.9 is a documentation- and diagnostics-corpus delta over 0.8.1. It adds **no language grammar rules and no semantic rules**. All value-inference and canonical-output behavior is inherited unchanged from 0.8.1; as the 0.8.1 release note already states, that version introduced no new value-inference or canonical-output rules, and 0.9 introduces none either.

What 0.9 changes is the precision of diagnostic obligations and the test corpus that exercises them:

1. **Strengthened diagnostic obligations** — see "Source locations" below. The core coordinate requirements (1-based line, half-open byte span, `InvalidUtf8` checked before grammar processing with line and span data) are **inherited from 0.8.1**; 0.9 tightens and completes them.
2. **A larger corpus with machine-checkable location oracles** — see "Fixture schema" below.

## Source locations

Source parse errors carry a 1-based line and a half-open byte span in the original input. This requirement is inherited from the 0.8.1 language spec and is not new in 0.9: the general requirement that source-content parse errors carry a 1-based source line number and a half-open byte-offset span is stated in [section 6, "Errors",](../0.8/spec.md#6-errors) of the 0.8.1 specification, and the raw-UTF-8 line-coordinate requirement for `InvalidUtf8` (validation before grammar processing, coordinates over raw bytes) is stated in [section 6.15, "Invalid UTF-8",](../0.8/spec.md#615-invalid-utf-8) of the same specification.

The source-coordinate rules above apply to every diagnostic surface, and the draft Rust accessor/envelope contract described in ["Rust reference implementation and C ABI test surfaces"](#rust-reference-implementation-and-c-abi-test-surfaces-contract-not-a-cross-language-api-requirement) below MUST agree with them. That agreement is a **draft reference-implementation claim of this unpublished 0.9 draft, not a CI-verified fact**; the Rust section itself carries the same caveat.

New or tightened in 0.9:

- Offsets refer to **raw input bytes**: BOM bytes and LF, lone CR and CRLF terminators are never removed or normalized before calculating offsets. CRLF counts as one terminator. A position inside a terminator belongs to the line that terminator closes.
- For `UnclosedCompound`, the diagnostic anchors the innermost unclosed opener: the line is the opener's line and the span runs from the opener to EOF. For multiline values, the opener starts at `(`, not at the pair's key.
- For `InvalidUtf8`, validation precedes grammar processing (inherited from 0.8.1 §6.15). New in 0.9: `start` MUST point at the first invalid sequence; the span MUST cover at least one original byte and stay within the input. The exact width is not fixed — implementations may cover different widths of the malformed subsequence. This sharpens the 0.8.1 recommendation (SHOULD, anchor at the first bad byte) into a MUST for the start only; no exact span width is newly mandated. I/O failures and writer rejections do not receive invented source locations.

## Corpus status

The 0.9 manifest covers **427 fixtures** in total, broken down as:

| Category | 0.8 | 0.9 |
| --- | --- | --- |
| `valid` | 228 | 240 |
| `invalid` | 90 | 165 |
| `unrepresentable` | 5 | 5 |
| `parseable-unrepresentable` | 4 | 4 |
| `strict-lossy` | 13 | 13 |
| **Total** | **340** | **427** |

The delta is 75 new `invalid` diagnostic fixtures under `invalid/diagnostics09/` and 12 `valid` regression fixtures under `valid/regressions09/`. The 427-fixture total is declared by [tests/manifest.json](tests/manifest.json) and is not locally verified in this draft. The raw-byte coordinate obligations above (offsets over raw input bytes, terminators never normalized) apply to every diagnostic location. Existing 0.8 fixtures are preserved unchanged; fixtures are not enumerated here.

## Fixture schema

The existing `invalid/<name>.ktav` / `<name>.json` pair remains. An oracle may additionally contain `expected_location`, with exactly one of these shapes:

```json
{"line": 2, "start": 12, "end": 27}
```

```json
{"line": 3, "start": 33, "minimum_end": 34}
```

`line` is positive; the remaining values are nonnegative byte offsets. `end` requires an exact endpoint; `minimum_end` requires a covering endpoint at least that large and no larger than the input. The two endpoint fields are mutually exclusive.

Runner obligations (distinct from the language-level diagnostic obligations above):

Inherited corpus-runner requirements — already required by [0.8.1 section 8.5, "Conformance Runner Contract",](../0.8/spec.md#85-conformance-runner-contract) and carried into 0.9 unchanged:

- A runner must pass every `raw_bytes` fixture through to implementations unmodified (no lossy decoding).
- A runner must reject a manifest whose `schema_version` names a schema newer than the schema it implements, rather than guess.
- A runner must validate the closed set of fixture categories and that each declared category count is exact.

New in 0.9 — location-oracle requirements; these extend the inherited manifest/count/raw-byte handling and do not replace it:

- A runner must check every declared location, not merely the error category.
- All fixtures under `invalid/diagnostics09/` require a location oracle.

## Rust reference implementation and C ABI test surfaces (contract, not a cross-language API requirement)

These obligations bind the Rust reference implementation and its native C ABI only. They are **not API requirements for implementations in other languages**, which may offer different APIs. These are draft claims in this unpublished 0.9 draft and are not asserted as verified by CI; none of the surface names below is an API name or requirement of the Ktav language itself.

The Rust reference implementation MUST exercise its test surfaces over the corpus as follows: the owned parser, the strict parser, the thin event parser and the formatter cover valid-UTF-8 fixtures; the file-oriented entry point (`from_file`) covers malformed byte inputs. The manifest counts every new fixture and flags malformed UTF-8 inputs as `raw_bytes`.

Direct error accessors and public envelope conversion in the Rust reference implementation MUST agree: for every diagnostic, the accessor-reported line and span MUST equal the source coordinates of the converted envelope.

The existing ten-field error-envelope schema MUST remain unchanged in 0.9. This migration makes its source coordinates complete and consistent with the direct Rust API; no envelope field is added, removed or renamed.

Native C ABI source operations in the reference implementation MUST follow the same location contract as the language-level coordinate requirements above.

The language-level coordinate contract above is normative. The human-readable message is not a cross-language coordinate oracle and is not normative.

## Publication status

Version 0.9 is draft and not published. `versions.ktav` continues to list 0.8.1 as the stable and latest version. No release metadata or generated spec outputs are produced in this directory.

## Supplemental API regressions

[These vectors](regressions/) are not a sixth conformance category. Compare UTF-8 bytes without normalizing BOM or line endings. `remove` rows contain source, path, segments and expected output. `edit` supplies operation parameters, including (source, path, value, output) for `reopened` and (Ktav value, wire JSON, output) for `multiline`. Cross each `transitions` context (prefix, path, suffix) with every old/new pair (Ktav, wire JSON). `escapes` uses zero-based occurrence indices. `wire` keeps raw JSON strings including duplicate keys; depth rows give depth and acceptance for ordinary and tagged leaves respectively. `typed`, `strings` and `cli` are inputs for binding and formatter tests.

`edges` adds exact inline replacements and insertions for `##` keys, physical-line trivia flags, quoted keys and rejected ABI inputs.

`format_edit` pairs source with formatted output, insertion paths with exact results, invalid escapes with their source spelling, and raw ABI JSON with duplicate keys.

`layout_wire` checks the exact result of replacing `cfg.k` with a string near the escape threshold and the reason and key path of ABI writer errors after JSON decoding.

`combined` covers nested edits, numeric tags at depth boundaries, duplicate keys and writer errors in arrays.

`wire_order` pairs source text with compact JSON wire in insertion order, including nested objects.

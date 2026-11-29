# OHPA roadmap

Updated 2026-11-29. Milestone names below are planning targets, not promised releases or dates. Concrete acceptance criteria live in the linked issues and [working document](docs/WORKING.md).

## Released and integrated

- OHPA v0.4.10: Docker and native HA amd64/arm64 published successfully ([CI](https://github.com/sin7ek/OHPA/actions/runs/46275271297)); intervention edit/delete, optional BUH status, existing metered energy boundary preserved. Field verification pending.
- Data Exporter v0.1.3: published. v0.1.4: PR #7 merged; pre-merge CI passed, post-merge publication and field verification pending. Seven research profiles, local preview/history/overlap, optional BUH status; no central upload.
- Branding v0.4.8 integrated; superseded PR #1 closed without reverting current assets.

## Prioritized backlog

| Priority / target | Scope | Issue |
|---|---|---|
| P0 | Real HA/Docker install, upgrade, registry and persistence validation | [#8](../../issues/8) |
| P0 | Release, ingress, storage and security test hardening | [#9](../../issues/9) |
| P1 / Exporter 0.2.0 | Secure voluntary contribution receiver | [#10](../../issues/10) |
| P1 | Research Inbox: quarantine, validate and accept/reject | [#11](../../issues/11) |
| P1 | Independent multi-installation VFM validation | [#12](../../issues/12) |
| P1 | Sensor discovery and multi-room export | [#13](../../issues/13) |
| P1 | Defrost recovery and optional visual frost evidence | [#14](../../issues/14) |
| v0.5 | Room comparison, comfort and ventilation | [#15](../../issues/15) |
| v0.6 | Dynamic dwelling model and regression | [#16](../../issues/16) |
| v0.7 | Controlled interventions and fan assistance | [#17](../../issues/17) |
| v0.8 | HA analytics sensors and multi-unit support | [#18](../../issues/18) |
| v0.9 | Validation, accessibility, retention, documentation | [#19](../../issues/19) |
| v1.0 | Stable release acceptance gates | [#20](../../issues/20) |

## Cross-cutting principles

Local and read-only by default. Explicit consent for research contributions, no automatic uploads or control, no secret in distributed clients. Measured, estimated and unknown are distinct. Independent flow comparisons must show provenance and coverage; no automatic calibration. Optional external MCP for HA requires a supported threat model and transport. Capacity curves require provenance; sizing and prediction remain separate. Validate integration semantics and avoid blanket compatibility claims.

## Release gates

Passing tests and builds, published versioned images, real install/upgrade checks, explicit coverage and uncertainty, no fabricated measurements or unsupported causal conclusions. Track actual evidence, not just implementation. Separate OHPA and Data Exporter versions.

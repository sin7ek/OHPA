# Changelog

## 0.1.4

- Detect the OpenAmber backup heater binary status and include it in the relevant research profiles.
- VFM reference rows exclude active or unknown heater status when mapped, independently of metered power.
- Preserve the existing VFM CSV schema; status is an additional selection criterion, not a power measurement.

## 0.1.3

- Native HA icon/logo and branded web header using existing OHPA assets.
- Optional export end time and local download history, with overlapping-period confirmation.
- Absolute period boundaries stay local; ZIP schema unchanged.

## 0.1.2

- Detect coherent integration prefixes from existing source-reviewed profiles; never overwrite mappings.
- Filter sensor roles and collect optional structured installation metadata.
- Expire cached preview bytes automatically after 15 minutes.
- Validate synthetic ZIP contents, privacy and metadata limits; verify exporter release metadata in CI.

## 0.1.1

- Persist local sensor mappings; consent is never persisted.
- Research eligibility check and actual ZIP preview with coverage and sample rows.
- Download exactly the previewed bytes using a short-lived one-use token.
- Require jointly observed mandatory series for non-VFM profiles; no comfort data without consent.

## 0.1.0

- Experimental standalone ingress app, sensor suggestions and seven research export profiles.
- Local ZIP with pseudonymous installation ID, relative time, measurement schema and coverage.
- VFM uses existing reference filter; other profiles retain event-aligned intervals.
- Manual email attachment only; no remote upload.

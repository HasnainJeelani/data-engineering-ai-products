# AutoDrift

AutoDrift is an AI-powered platform that detects data drift across batch and
streaming pipelines and automatically remediates issues before downstream
systems break.

## Key Capabilities
- Schema drift detection
- Null distribution drift
- Volume anomalies
- Freshness SLA violations
- Auto-remediation (coming soon)

## Target Users
- Data Engineers
- Platform Teams
- Enterprises with critical pipelines

## Architecture (MVP)
- Connectors ingest metadata & samples
- Drift detectors analyze changes
- Core engine emits alerts & metrics
- API exposes drift events

## Status
MVP Phase 1 – Drift Detection Engine
# Changelog

## 0.1.0 (unreleased)

- DeerMem `MemoryStorage` provider that stores memory in KurrentDB streams
- `kurrent` run-event store, selected with `run_events.backend: kurrent`
- Optional canonical kurrent-agents events for facts and conversations

Needs a DeerFlow with the `run_event_store` extension hook
(`deerflow-extension-api` 0.2.14 or later)

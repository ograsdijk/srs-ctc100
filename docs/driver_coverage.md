# Driver Coverage Matrix

This matrix tracks implementation scope from the CTC100 remote programming section (manual pages 79-117).

## Implemented foundations

- Transport layer: Serial, Ethernet, GPIB
- Protocol layer: line parsing, verbose mode handling, device error extraction
- Client helpers: identify, status byte, trigger, reset, self-test, output accessors
- Namespace API: System, Program, IEEE488, Channel + PID/Tune/Alarm/Cal
- Wait helpers: operation complete, channel ramp complete, channel tune complete
- Macro helpers: list, get text, define, purge

## Catalog status

Current tracked command specs: 142 entries in `COMMAND_CATALOG`.

The repository now includes a manual parser and coverage utility (`srs_ctc100.manual_parser.catalog_coverage`) that compares normalized command heads extracted from
`CTC100_remote_programming_pages79_117_clean.md` against the in-repo catalog. This provides a testable, regression-resistant path to full command parity.

Latest generated parity snapshot (`docs/manual_catalog_coverage.md`):

- Manual command count: 110
- Catalog command count: 142
- Covered count: 110
- Coverage ratio: 100.00%

### Category coverage snapshot

- `ieee488`: base command set and register commands
- `misc`: identification, output snapshots, menu/output enable/systemtime
- `system`: COM, display, IP, logging, and reset controls
- `program`: define/run/kill/geterror core flow
- `channel`: value and structural channel controls
- `channel.pid`: control loop operation and tuning zones
- `channel.tune`: autotune controls
- `channel.alarm`: alarm controls and mask query
- `channel.cal`: calibration type/offset/gain

## Next completion steps

- Add fixture-backed tests per command family for positive and negative behavior.
- Add hardware contract tests for representative commands on each transport.
- Add richer typed enums for list-valued arguments and bounds validation.
- Add full documentation table mapping each command to method entry points.

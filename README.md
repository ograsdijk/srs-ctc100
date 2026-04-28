# srs-ctc100

Python driver for the Stanford Research Systems CTC100.

## Current status

Implemented foundations:

- Synchronous client API
- Transport adapters: Serial, Ethernet (TCP/Telnet-style), GPIB
- Protocol response parsing for low/medium/high verbosity
- Device error parsing and typed exceptions
- Structured command namespaces: System, Program, IEEE488, Channel (+ PID/Tune/Alarm/Cal)
- Expanded command catalog mapped to manual pages 79-117

## What this driver gives you

- One high-level client (`CTC100`) for all transports
- Typed namespaces for common control areas (`system`, `program`, `channel(...).pid`, `channel(...).tune`, etc.)
- Raw command escape hatch (`execute`, `query_string`, `query_float`) for anything not yet wrapped
- Manual-catalog parity tooling and a generated coverage report

## Installation

Base package:

```bash
pip install -e .
```

## Import pattern

```python
from srs_ctc100 import (
	CTC100,
	SerialTransport,
	EthernetTransport,
	GpibTransport,
)
```

## Quick start (Serial)

```bash
pip install -e .[serial]
```

With GPIB transport:
	print(ctc.identify())
	ctc.output_enable(True)
	out1 = ctc.channel("Out1")
	out1.set_value(1.0)
	print(ctc.channel("In1").value())
```

## Quick start (TCP / Ethernet)

```python
from srs_ctc100 import CTC100, EthernetTransport

transport = EthernetTransport(host="192.168.0.2", port=23, timeout=3.0)
with CTC100(transport) as ctc:
	print(ctc.identify())
	print(ctc.get_output_snapshot())
```

## Quick start (GPIB)

```python
from srs_ctc100 import CTC100, GpibTransport

transport = GpibTransport(resource_name="GPIB0::4::INSTR", timeout_ms=3000)
with CTC100(transport) as ctc:
	print(ctc.identify())
	print(ctc.get_status_byte_decoded())
```

## Common controls

### Read and write channels

```python
with CTC100(SerialTransport(port="COM3", baudrate=9600, timeout=1.0)) as ctc:
	ctc.output_enable(True)

	heater = ctc.channel("Out1")
	sensor = ctc.channel("In1")

	heater.set_value(2.5)
	print("Heater set value:", heater.value())
	print("Sensor:", sensor.value())
```

### Configure PID

```python
from srs_ctc100 import PIDMode

with CTC100(SerialTransport(port="COM3", baudrate=9600, timeout=1.0)) as ctc:
	out1 = ctc.channel("Out1")
	pid = out1.pid

	pid.set_input_channel("In1")
	pid.set_gains(p=2.0, i=0.1, d=0.01)
	pid.set_ramp_rate(1.0)
	pid.set_setpoint(50.0)
	pid.set_mode(PIDMode.ON)

	done = ctc.wait_for_ramp_complete("Out1", timeout_s=600.0, poll_s=0.5)
	print("Ramp done:", done)
```

### Run autotune

```python
from srs_ctc100 import TuneMode, TuneType

with CTC100(SerialTransport(port="COM3", baudrate=9600, timeout=1.0)) as ctc:
	tune = ctc.channel("Out1").tune
	tune.set_type(TuneType.MODERATE)
	tune.set_mode(TuneMode.STEP)

	done = ctc.wait_for_tune_complete("Out1", timeout_s=1800.0, poll_s=1.0)
	print("Tune done:", done)
```

### Configure alarms

```python
from srs_ctc100 import AlarmMode, AlarmRelay

with CTC100(SerialTransport(port="COM3", baudrate=9600, timeout=1.0)) as ctc:
	alarm = ctc.channel("In1").alarm
	alarm.set_limits(minimum=10.0, maximum=80.0)
	alarm.set_mode(AlarmMode.LEVEL)
	alarm.set_relay(AlarmRelay.A)
	print("Alarm mask:", alarm.mask())
```

### Macros and program controls

```python
with CTC100(SerialTransport(port="COM3", baudrate=9600, timeout=1.0)) as ctc:
	ctc.program.define("Hello", 'print "hello from macro"')
	ctc.program.run("Hello")
	print("Stored macros:", ctc.list_macros())
```

### Low-level/raw commands

```python
with CTC100(SerialTransport(port="COM3", baudrate=9600, timeout=1.0)) as ctc:
	ctc.execute("*TRG")
	rate = ctc.query_string("System.Other.A/D rate?")
	value = ctc.query_float("In1?")
	print(rate, value)
```

## IEEE 488 status helpers

```python
with CTC100(SerialTransport(port="COM3", baudrate=9600, timeout=1.0)) as ctc:
	print(ctc.get_status_byte())
	print(ctc.get_status_byte_decoded())
	print(ctc.self_test_code())
	print(ctc.self_test_result())
```

## Error handling

If verbose mode is low, device errors are usually queued and can be drained via `geterror`.

```python
from srs_ctc100 import CTC100, DeviceError, SerialTransport

with CTC100(SerialTransport(port="COM3", baudrate=9600, timeout=1.0)) as ctc:
	try:
		ctc.execute("thisIsNotARealCommand")
	except DeviceError as err:
		print("Immediate device error:", err)

	print("Queued error:", ctc.get_error())
```
All optional transports:

```bash
pip install -e .[all]
```

## Quick start

```python
from srs_ctc100 import CTC100, SerialTransport

transport = SerialTransport(port="COM3", baudrate=9600, timeout=1.0)
with CTC100(transport) as ctc:
	print(ctc.identify())
	ctc.output_enable(True)
	out1 = ctc.channel("Out1")
	out1.set_value(1.0)
	print(ctc.channel("In1").value())
```

## Test

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

Optional hardware integration contract tests are environment-gated and skipped by default.

```bash
# Serial
set CTC100_TEST_SERIAL=1
set CTC100_SERIAL_PORT=COM3
set CTC100_SERIAL_BAUD=9600

# Ethernet
set CTC100_TEST_ETHERNET=1
set CTC100_ETHERNET_HOST=192.168.0.2
set CTC100_ETHERNET_PORT=23

# GPIB
set CTC100_TEST_GPIB=1
set CTC100_GPIB_RESOURCE=GPIB0::4::INSTR

PYTHONPATH=src python -m unittest tests.test_integration_contract -v
```

## Coverage tracking

See [docs/driver_coverage.md](docs/driver_coverage.md) for the current command-family coverage status and remaining tasks for full parity.

An auto-generated parity snapshot is also available at [docs/manual_catalog_coverage.md](docs/manual_catalog_coverage.md).

Current measured manual-vs-catalog parity: 100.00% command-head coverage under normalized matching rules (see the generated report for details).

Regenerate the parity report:

```bash
PYTHONPATH=src python -m srs_ctc100.coverage_report --manual CTC100_remote_programming_pages79_117_clean.md --output docs/manual_catalog_coverage.md
```

## Notes and limitations

- The parity metric uses normalized command-head matching for progress tracking; it is not a formal protocol proof.
- Integration tests for Serial/Ethernet/GPIB are intentionally skipped unless enabled via environment flags.
- If your CTC100 is configured with non-default COM/IP settings, update transport parameters accordingly.

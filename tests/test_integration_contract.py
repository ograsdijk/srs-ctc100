from __future__ import annotations

import os
import unittest

from srs_ctc100.client import CTC100
from srs_ctc100.protocol import VerboseMode
from srs_ctc100.transport import EthernetTransport, GpibTransport, SerialTransport


class IntegrationContractTests(unittest.TestCase):
    @unittest.skipUnless(os.getenv("CTC100_TEST_SERIAL") == "1", "Serial hardware integration test disabled")
    def test_serial_identify(self) -> None:
        port = os.getenv("CTC100_SERIAL_PORT", "COM3")
        baudrate = int(os.getenv("CTC100_SERIAL_BAUD", "9600"))
        timeout_s = float(os.getenv("CTC100_SERIAL_TIMEOUT", "1.0"))

        with CTC100(SerialTransport(port=port, baudrate=baudrate, timeout=timeout_s), verbose=VerboseMode.MEDIUM) as client:
            ident = client.identify()
            self.assertIn("CTC100", ident)

    @unittest.skipUnless(os.getenv("CTC100_TEST_ETHERNET") == "1", "Ethernet integration test disabled")
    def test_ethernet_identify(self) -> None:
        host = os.getenv("CTC100_ETHERNET_HOST", "192.168.0.2")
        port = int(os.getenv("CTC100_ETHERNET_PORT", "23"))
        timeout_s = float(os.getenv("CTC100_ETHERNET_TIMEOUT", "3.0"))

        with CTC100(EthernetTransport(host=host, port=port, timeout=timeout_s), verbose=VerboseMode.MEDIUM) as client:
            ident = client.identify()
            self.assertIn("CTC100", ident)

    @unittest.skipUnless(os.getenv("CTC100_TEST_GPIB") == "1", "GPIB integration test disabled")
    def test_gpib_identify(self) -> None:
        resource = os.getenv("CTC100_GPIB_RESOURCE")
        if not resource:
            self.skipTest("CTC100_GPIB_RESOURCE not set")

        timeout_ms = int(os.getenv("CTC100_GPIB_TIMEOUT_MS", "3000"))

        with CTC100(GpibTransport(resource_name=resource, timeout_ms=timeout_ms), verbose=VerboseMode.MEDIUM) as client:
            ident = client.identify()
            self.assertIn("CTC100", ident)


if __name__ == "__main__":
    unittest.main()

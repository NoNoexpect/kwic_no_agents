import socket
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from extension.transforms import alphabetical, rotations

CLI = [sys.executable, str(Path(__file__).with_name("kwic.py"))]
DATA = "\ufeff  Blue\tsky\r\n \nAPPLE\u3000tree\nSolo"
EXPECTED = b"APPLE tree\nBlue sky\nsky Blue\nSolo\ntree APPLE\n"


class TestKWIC(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.output = Path(directory.name) / "result file.txt"

    def test_rotations(self):
        self.assertEqual(list(rotations(["a b c", "x x", " ", ""])),
                         ["a b c", "b c a", "c a b", "x x", "x x"])

    def test_stable_sort(self):
        self.assertEqual(alphabetical(["B", "a", "A"]), ["a", "A", "B"])

    def test_file(self):
        path = self.output.with_name("input.txt")
        for data, expected in [(DATA, EXPECTED), (" \n\t", b""), ("", b"")]:
            path.write_bytes(data.encode())
            subprocess.run(CLI + ["-i", path, "-o", self.output], check=True)
            self.assertEqual(self.output.read_bytes(), expected)

    def test_socket_eof(self):
        with subprocess.Popen(CLI + ["--port", "0", "-o", self.output],
                              stdout=subprocess.PIPE, text=True) as process:
            try:
                port = int(process.stdout.readline().split(":")[-1])
                with socket.create_connection(("127.0.0.1", port), timeout=5) as client:
                    client.sendall(DATA.encode())
                    with self.assertRaises(subprocess.TimeoutExpired):
                        process.wait(timeout=0.2)
                    self.assertFalse(self.output.exists())
                self.assertEqual(process.wait(timeout=5), 0)
                self.assertEqual(self.output.read_bytes(), EXPECTED)
            finally:
                if process.poll() is None:
                    process.kill()

    def test_invalid_arguments(self):
        for args in [[], ["--port", "-1"], ["--port", "0", "-i", "sample.txt"]]:
            result = subprocess.run(CLI + args + ["-o", self.output],
                                    stderr=subprocess.PIPE)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(self.output.exists())

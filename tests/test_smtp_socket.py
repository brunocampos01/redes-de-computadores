"""End-to-end test: runs the 4 SMTP simulator scripts as real processes."""
import subprocess
import sys
import threading
import unittest
from pathlib import Path

SMTP_DIR = Path(__file__).resolve().parent.parent / 'smtp_socket'
TIMEOUT = 10


def start(script, **kwargs):
    return subprocess.Popen(
        [sys.executable, '-u', str(SMTP_DIR / script)],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, **kwargs,
    )


class SmtpFlowTest(unittest.TestCase):
    def setUp(self):
        self.servers = []
        for script in ('server_2.py', 'server_1.py'):
            proc = start(script)
            self.servers.append(proc)
            line = proc.stdout.readline()  # waits until the server is listening
            self.assertIn('started', line, proc.stderr.read() if proc.poll() is not None else '')
            # Keep draining the server output so a full pipe never blocks it.
            threading.Thread(target=proc.stdout.read, daemon=True).start()

    def tearDown(self):
        for proc in self.servers:
            proc.kill()
            proc.communicate()

    def send_and_receive(self, text):
        client_2 = start('client_2.py')
        client_1 = start('client_1.py', stdin=subprocess.PIPE)
        out_1, err_1 = client_1.communicate(text + '\n', timeout=TIMEOUT)
        out_2, err_2 = client_2.communicate(timeout=TIMEOUT)
        self.assertEqual(client_1.returncode, 0, err_1)
        self.assertEqual(client_2.returncode, 0, err_2)
        self.assertIn('Message sent!', out_1)
        self.assertIn('Message received', out_2)
        return out_2

    def test_message_goes_from_alice_to_bob(self):
        out = self.send_and_receive('hello bob')
        self.assertIn("'payload': 'hello bob'", out)

    def test_servers_handle_more_than_one_message(self):
        self.send_and_receive('first')
        out = self.send_and_receive('second')
        self.assertIn("'payload': 'second'", out)

    def test_message_larger_than_buffer_is_not_truncated(self):
        big = 'x' * 5000
        out = self.send_and_receive(big)
        self.assertIn(big, out)


if __name__ == '__main__':
    unittest.main()

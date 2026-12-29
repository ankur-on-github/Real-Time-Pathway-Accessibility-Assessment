import unittest

from desktop import command


class DesktopTests(unittest.TestCase):
    def test_live_commands(self):
        self.assertEqual(command("simulate", True)[-2:], ["simulate", "--benchmark"])
        self.assertEqual(command("live")[-2:], ["live", "--private"])
        self.assertEqual(command("verify", True)[-2:], ["verify", "--simulate"])
        with self.assertRaises(ValueError):
            command("other")

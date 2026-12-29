import unittest

from desktop import command


class DesktopTests(unittest.TestCase):
    def test_live_commands(self):
        self.assertEqual(command("simulate", True)[-2:], ["simulate", "--benchmark"])
        self.assertEqual(command("live")[-2:], ["live", "--private"])
        self.assertEqual(command("verify", True)[-2:], ["verify", "--simulate"])
        with self.assertRaises(ValueError):
            command("other")

    def test_profile_and_phone_are_explicit(self):
        profile = dict(folder="pair", setup="setup.json", empty="example image.png")
        with self.assertRaises(ValueError):
            command("paired")
        cmd = command("paired", profile=profile, phone=("127.0.0.1", "phone.crt"))
        self.assertIn("example image.png", cmd)
        self.assertIn("live", cmd)
        self.assertEqual(cmd[-4:], ["--phone-host", "127.0.0.1", "--phone-cert", "phone.crt"])
        for mode in ("live", "verify", "offline"):
            with self.assertRaises(ValueError):
                command(mode, phone=("127.0.0.1", "phone.crt"))
        with self.assertRaises(ValueError):
            command("simulate", phone=("0.0.0.0", "phone.crt"))

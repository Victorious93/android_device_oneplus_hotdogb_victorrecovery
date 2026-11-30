"""Static recovery device-tree gates; not a replacement for device testing."""
from pathlib import Path
import re
import unittest


BOARD = (Path(__file__).resolve().parents[1] / "BoardConfig.mk").read_text(encoding="utf-8")


class RecoveryTreeSafetyTest(unittest.TestCase):
    def test_only_exact_oneplus_7t_codename_is_asserted(self):
        matches = re.findall(r"^TARGET_OTA_ASSERT_DEVICE\s*:?=\s*(.+)$", BOARD, flags=re.MULTILINE)
        self.assertEqual(matches, ["hotdogb"])

    def test_no_fabricated_future_security_patch_dates(self):
        self.assertNotRegex(BOARD, r"(?m)^\s*(?:PLATFORM|VENDOR)_SECURITY_PATCH\s*:?=\s*20[5-9][0-9]-")
        self.assertNotIn("2099-12-31", BOARD)

    def test_device_name_is_hotdogb(self):
        self.assertRegex(BOARD, r"(?m)^DEVICE_PATH\s*:?=\s*device/oneplus/hotdogb$")


if __name__ == "__main__":
    unittest.main()

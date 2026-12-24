"""Exercise the CA installer contract and release checks on temporary copies."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


class Templates(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for name in ("templates", "scripts"):
            shutil.copytree(ROOT / name, self.root / name, ignore=shutil.ignore_patterns("__pycache__"))
        for name in ("CHANGELOG.md", "ca_profile.xml", "icon.png", "screenshots"):
            (self.root / name).symlink_to(ROOT / name)
        self.server = self.root / "templates/yunkan-cpu.xml"
        self.trainer = self.root / "templates/yunkan-trainer.xml"

    def check_templates(self, *args, error=None):
        result = subprocess.run([sys.executable, "scripts/check-templates.py", *args],
                                cwd=self.root, capture_output=True, text=True)
        if error:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_release_sync_preserves_both_apps(self):
        before = [p.read_bytes() for p in (self.server, self.trainer)]
        self.check_templates("--sync-changes")
        self.assertEqual(before, [p.read_bytes() for p in (self.server, self.trainer)])
        self.check_templates()

    def test_branch_regressions(self):
        for tag, field, attr, value, reason in (
            ("nvidia", "Tag", None, "latest", "expected only openvino and nvidia"),
            ("nvidia", "Repository", None, "martin888/yunkan-cpu:latest", "check image alias"),
            ("nvidia", "ExtraParams", None, "", "runtime options"),
            ("nvidia", "Config[@Target='NVIDIA_DRIVER_CAPABILITIES']", "Default", "compute", "GPU variables"),
            ("openvino", "Config[@Type='Device']", "Default", "", "invalid Intel device"),
            ("openvino", "Config[@Target='SKYVIEW_SELF_CONTAINER_NAME']", "Default", "SkyView", "self-container"),
            ("openvino", "Config[@Target='/etc/machine-id']", "Mode", "rw", "read-only"),
            ("nvidia", "Config[@Target='/sys/class/dmi/id/product_uuid']", "Required", "false", "identity"),
            ("nvidia", "Config[@Target='/app/data/recordings']", "Default", "/tmp", "storage"),
        ):
            with self.subTest(tag=tag, field=field):
                tree = ET.parse(ROOT / "templates/yunkan-cpu.xml")
                el = tree.find(f"Branch[Tag='{tag}']/{field}")
                if attr:
                    el.set(attr, value)
                else:
                    el.text = value
                tree.write(self.server, encoding="utf-8")
                self.check_templates(error=reason)

    def test_partial_config_cannot_rely_on_inheritance(self):
        tree = ET.parse(self.server)
        branch = tree.find("Branch[Tag='nvidia']")
        branch.remove(branch.find("Config[@Target='/var/run/docker.sock']"))
        tree.write(self.server, encoding="utf-8")
        self.check_templates(error="Docker mount changed")

    def test_no_duplicate_listing(self):
        shutil.copyfile(self.server, self.server.with_name("yunkan-trt.xml"))
        self.check_templates(error="expected only SkyView and SkyView-Trainer")

    def test_cannot_shorten_history_or_override_it_in_one_branch(self):
        for file in (self.server, self.trainer):
            tree = ET.parse(file)
            tree.find("Changes").text = tree.findtext("Changes").splitlines()[1]
            tree.write(file, encoding="utf-8")
            self.check_templates(error="incomplete or outdated Changes")
            self.check_templates("--sync-changes")
        tree = ET.parse(self.server)
        ET.SubElement(tree.find("Branch"), "Changes").text = "One release"
        tree.write(self.server, encoding="utf-8")
        self.check_templates(error="branch overrides")


if __name__ == "__main__":
    unittest.main()

"""Local checks for SkyView's Unraid templates. Run CA Validate and Scan separately."""
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/mrtian2016/yunkan-unraid-templates/main/"
BLOB = "https://github.com/mrtian2016/yunkan-unraid-templates/blob/main/"
ATTRS = set("Name Target Default Mode Description Type Display Required Mask".split())
MODES = {
    "Variable": {""}, "Device": {""}, "Label": {""}, "Port": {"tcp", "udp"},
    "Path": {"ro", "rw", "ro,slave", "rw,slave", "ro,shared", "rw,shared"},
}
# SkyView's subset of https://ca.unraid.net/submit/help/repository-xml
CATEGORIES = {"AI:", "MediaApp:Video", "HomeAutomation:", "Security:", "Productivity:"}
MARKUP = re.compile(r"\*\*|`|!?\[[^\]]*\]\(|^#{1,6}\s|<[^>]+>", re.M)
errors = []


def check(ok, message):
    if not ok:
        errors.append(f"{path.name}: {message}")


def plain(value, field):
    check(value.strip() and not MARKUP.search(value), f"{field} must be plain text")
    check(not re.search(r"[一-鿿]", value), f"{field} must be in English")


def validate_config(c):
    name = c.get("Name", "?")
    check(set(c.attrib) == ATTRS and name.strip(), f"{name}: expected nine attributes")
    check(not c.text and not len(c), f"{name}: put initial values in Default only")
    plain(c.get("Description", ""), name)
    kind, mode = c.get("Type"), c.get("Mode")
    target, default = c.get("Target", ""), c.get("Default", "")
    check(mode in MODES.get(kind, set()), f"{name}: invalid Type or Mode")
    check(c.get("Display") in {"always", "advanced", "always-hide", "advanced-hide"},
          f"{name}: invalid Display")
    for flag in ("Mask", "Required"):
        check(c.get(flag) in {"true", "false"}, f"{name}: invalid {flag}")
    if kind == "Device":
        check(not target and default == "/dev/dri", f"{name}: invalid Intel device")
        check("remove" in c.get("Description", "").lower(), f"{name}: missing removal guidance")
    else:
        check(target.strip(), f"{name}: missing Target")
    if kind == "Path" and default.startswith("/etc/"):
        check(mode == "ro", f"{name}: /etc must be read-only")
    if kind == "Port":
        check(target.isdigit() and 0 < int(target) <= 65535 and target == default,
              f"{name}: check port number for host networking")
        check("host networking" in c.get("Description", "").lower(), f"{name}: explain host mode")


def validate_app(t):
    check(t.tag == "Container" and t.get("version") == "2", "expected Container version 2")
    for tag in ("Name", "Overview", "Repository", "Category", "WebUI", "Changes",
                "ReadMe", "Requires", "ExtraSearchTerms"):
        check(len(t.findall(tag)) == 1 and t.findtext(tag).strip(), f"expected one {tag}")
    for tag in ("Overview", "Changes", "Requires"):
        plain(t.findtext(tag, ""), tag)
        check(all(not len(node) for node in t.findall(tag)), f"{tag} contains markup")
    name = t.findtext("Name", "")
    check(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", name), "invalid container name")
    check(t.findtext("Repository") == f"martin888/{path.stem}:latest", "check image alias")
    check(any(t.findtext(tag, "").startswith("https://") for tag in ("Support", "Project")),
          "missing Support or Project")
    categories = set(t.findtext("Category", "").split())
    check("AI:" in categories and categories <= CATEGORIES, "check categories")
    check(t.findtext("Network") == "host" and t.findtext("Privileged") == "false",
          "check host network and privileges")
    check(not t.findtext("PostArgs") and t.findtext("ExtraParams", "") in
          {"", "--runtime=nvidia", "--runtime=nvidia --shm-size 1gb"}, "review Docker options")
    configs = t.findall("Config")
    for c in configs:
        validate_config(c)
    ports = {c.get("Target") for c in configs if c.get("Type") == "Port" and c.get("Mode") == "tcp"}
    ui = re.fullmatch(r"http://\[IP\]:\[PORT:(\d+)\]/(health)?", t.findtext("WebUI", ""))
    check(ui and ui[1] in ports, "WebUI must use a matching TCP port")
    trainer = path.stem == "yunkan-trainer"
    if trainer:
        c = t.find("Config[@Target='TRAINER_TOKEN']")
        check(c is not None and all(c.get(k) == v for k, v in
              dict(Default="", Mask="true", Required="true", Display="always", Type="Variable").items()),
              "trainer token must be blank, masked and required")
    else:
        check(len(t.findall("Screenshot")) == 2, "expected both screenshots")
        check("Docker socket" in t.findtext("Requires", ""), "missing Docker socket disclosure")
        check(any(c.get("Target") == "SKYVIEW_SELF_CONTAINER_NAME" and
                  c.get("Default") == name for c in configs), "container name mismatch")
    check(t.findtext("ReadMe", "").split("#")[0] == BLOB + "README.md", "check ReadMe link")
    changes = t.findtext("Changes", "")
    check(BLOB + "CHANGELOG.md" in changes, "missing history link")
    section = history.split("## SkyView-Trainer\n")
    expected = re.findall(r"^### (\d+\.\d+\.\d+)\b", section[-1 if trainer else 0], re.M)[:3]
    check(expected and re.findall(r"^(\d+\.\d+\.\d+)\b", changes, re.M) == expected,
          "recent versions differ from CHANGELOG.md")


history = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
templates = sorted((ROOT / "templates").glob("*.xml"))
path = ROOT / "ca_profile.xml"
for variant in ("cpu", "cuda", "trt", "openvino", "trainer"):
    check((ROOT / "templates" / f"yunkan-{variant}.xml") in templates, f"missing {variant} template")
for path in [path, *templates]:
    try:
        tree = ET.parse(path).getroot()
    except (ET.ParseError, OSError) as exc:
        check(False, str(exc))
        continue
    check(tree.findtext("Icon"), "missing icon")
    for tag in ("Icon", "Screenshot", "Photo"):
        for link in tree.findall(tag):
            url = link.text or ""
            check(url.startswith(RAW) and (ROOT / url[len(RAW):]).is_file(), f"check {tag} URL")
    if path.name == "ca_profile.xml":
        plain(tree.findtext("Profile", ""), "Profile")
    else:
        validate_app(tree)
if errors:
    sys.exit("\n".join(errors))
print(f"Local checks passed for ca_profile.xml and {len(templates)} SkyView templates.")

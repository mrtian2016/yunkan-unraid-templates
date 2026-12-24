"""Local checks for SkyView's Unraid templates. Run CA Validate and Scan separately."""
import argparse
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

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
MARKUP = re.compile(r"\*\*|`|!?\[[^\]]*\]\(|^#{1,6}\s|</?[A-Za-z][^>\n]*>", re.M)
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


def release_history(server_version):
    # Keep the two products separate. Include dated template-only updates as well.
    sections = re.split(r"^## (.+)$", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), flags=re.M)
    if sections[1::2] != ["SkyView server", "SkyView-Trainer"]:
        sys.exit("CHANGELOG.md: expected SkyView server and SkyView-Trainer sections")
    result = {}
    for product, body in zip(sections[1::2], sections[2::2]):
        versions = re.findall(r"^### (\d+\.\d+\.\d+)\b", body, re.M)
        if not versions or len(set(versions)) != len(versions):
            sys.exit(f"CHANGELOG.md: missing or duplicate versions for {product}")
        if product == "SkyView server" and server_version and versions[0] != server_version:
            sys.exit(f"CHANGELOG.md: latest server version is {versions[0]}, expected {server_version}")
        if any(not entry.strip() for entry in re.split(r"^### .+$", body, flags=re.M)[1:]):
            sys.exit(f"CHANGELOG.md: empty release in {product}")
        # Only strip the presentation markup used in this repository. Keep all text.
        body = re.sub(r"^### ", "", body.strip(), flags=re.M)
        body = body.replace("**", "").replace("`", "")
        if MARKUP.search(body) or re.search(r"[一-鿿]", body):
            sys.exit(f"CHANGELOG.md: unsupported formatting or non-English text in {product}")
        result[product] = body
    return result


def sync_changes(path, expected):
    # Replace only the text inside the existing tag. Never reserialize Config entries.
    xml = path.read_text(encoding="utf-8")
    if xml.count("<Changes>") != 1 or xml.count("</Changes>") != 1:
        sys.exit(f"{path.name}: expected one Changes block")
    before, after = xml.split("<Changes>")
    current, tail = after.split("</Changes>")
    headings = re.compile(r"^(\d+\.\d+\.\d+|Template update)(?: \([0-9-]+\))?$", re.M)
    missing = set(headings.findall(current)) - set(headings.findall(expected))
    if missing:
        sys.exit(f"{path.name}: refusing to drop existing releases: {sorted(missing)}")
    updated = before + "<Changes>\n" + escape(expected) + "\n</Changes>" + tail
    ET.fromstring(updated)
    if updated != xml:
        path.write_text(updated, encoding="utf-8")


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
    expected = history["SkyView-Trainer" if trainer else "SkyView server"]
    check(t.findtext("Changes", "").strip() == expected,
          "incomplete or outdated Changes. Check CHANGELOG.md and run --sync-changes")


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--sync-changes", action="store_true",
                    help="write the complete English CHANGELOG.md sections into the templates")
parser.add_argument("--server-version", help="check the latest server entry against the release version")
args = parser.parse_args()
history = release_history(args.server_version)
templates = sorted((ROOT / "templates").glob("*.xml"))
path = ROOT / "ca_profile.xml"
for variant in ("cpu", "cuda", "trt", "openvino", "trainer"):
    check((ROOT / "templates" / f"yunkan-{variant}.xml") in templates, f"missing {variant} template")
for path in [path, *templates]:
    try:
        if args.sync_changes and path in templates:
            product = "SkyView-Trainer" if path.stem == "yunkan-trainer" else "SkyView server"
            sync_changes(path, history[product])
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

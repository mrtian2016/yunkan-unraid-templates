# SkyView for Unraid

SkyView (YunKan) records IP cameras on your Unraid server. The free edition supports two cameras. Pro adds AI detection, cloud uploads, automations and other features. See the [full release notes](CHANGELOG.md) and [installation guide](https://yun-kan.com/docs/install-unraid).

## Before you upgrade

**Back up before moving from 0.9.x to 1.0.** Stop the server, copy the data directory and save important recordings separately. Export your MySQL or MariaDB database if you use one. To roll back, restore the backup. If you run a version older than 0.9.49, update to 0.9.65 first.

## Choose one server

In Unraid, open **Apps** and search for **SkyView**. Select one server template. All four use the same host ports and default storage paths.

| Template | Hardware | Before installing |
| --- | --- | --- |
| SkyView | CPU | No GPU required |
| SkyView-OpenVINO | Intel graphics | Check for `/dev/dri`. If missing, install Intel GPU TOP and reboot. Remove the device entry if unavailable or choose SkyView. |
| SkyView-CUDA | NVIDIA GPU | Install NVIDIA Driver and verify the GPU with `nvidia-smi`. |
| SkyView-TRT | NVIDIA GPU | Same image and requirements as SkyView-CUDA since version 1.0. Keep whichever template you already use. |

The CPU and OpenVINO images also support Hailo accelerators with the appropriate host driver and device passthrough.

## Installation

1. Review the mounts before clicking **Apply**. The server uses read-only host identifiers for licensing. The writable Docker socket allows in-app updates and grants control over Docker on the host, including other containers and access to host files. Only grant that access to software you trust.
2. Keep the database and settings in the data directory (default `/mnt/user/appdata/yunkan/data`). Set the recordings directory to a share with enough space for video. The default is `/mnt/user/appdata/yunkan/data/recordings`.
3. If you change an existing recording mount, stop SkyView and copy its contents to the new host path first. To keep older footage in place, keep the original mapping and add a writable mount such as `/recordings2`. Select the new location in Storage.
4. If you rename the container, set `SKYVIEW_SELF_CONTAINER_NAME` to the same name. The server uses the host time zone. Remove a legacy `TZ=Etc/UTC` override if you want local time.
5. Click **Apply**, then **WebUI**. Choose SQLite for a standalone setup, create an administrator account and add cameras.

Host networking uses the application's listening ports directly. Editing the port fields in Unraid does not remap them. Use TCP 23406 for the WebUI and app, UDP 23515 for WebRTC and TCP 23880 for RTSP on the LAN. Keep internal media services private. For access from outside your LAN, follow the [remote access guide](https://yun-kan.com/docs/remote-access).

## Local training

SkyView-Trainer is an optional companion to any server template. It needs a SkyView Pro administrator account with training enabled and an NVIDIA GPU on the trainer host. Install the NVIDIA Driver plugin and check `nvidia-smi`.

1. In the main WebUI open **Settings → Training**, enter the trainer's LAN address (for example `http://192.168.1.10:28900`), generate a token and save.
2. Paste the same token into the trainer template. Keep the HTTP service private to your LAN. If you change `TRAINER_PORT`, update the server's trainer address and the WebUI link.
3. Open **Training** on the main server to check connectivity, review labels, run a job and activate the resulting model. The trainer's own WebUI opens the health check. No shared folder is required.

## Publishing to CA (current portal, 2026)

> The old route (PR against `Squidly271/Community-Applications-Moderators` editing `Repositories.json`) is **deprecated** as of 2026 — PR #15 was closed in April 2026 with "wrong process". Submissions now go through the official portal at [ca.unraid.net/submit](https://ca.unraid.net/submit).

### 0. Repository preflight

Run `python3 scripts/check-templates.py` from the repository root to check the local files. The portal checks the public repository separately.

1. Repo is public and active
2. Root contains an OSI-approved `LICENSE` (this repo: MIT)
3. Root contains a `ca_profile.xml` with a non-empty `<Profile>` section
4. Valid Docker template XMLs (here: `templates/yunkan-{cpu,openvino,cuda,trt,trainer}.xml`)
5. (in portal) **Validate** + **Scan** both pass

Reference starter: [unraid/unraid-community-apps-starter](https://github.com/unraid/unraid-community-apps-starter)

### 1. Submit via the portal

1. Open [ca.unraid.net/submit](https://ca.unraid.net/submit) → sign in with GitHub OAuth (`mrtian2016`)
2. Paste the repo URL: `https://github.com/mrtian2016/yunkan-unraid-templates`
3. Click **Validate** → portal checks the preflight items above and parses `ca_profile.xml` + every `templates/*.xml`
4. Click **Scan** → security scan
5. All green → click **Submit** → enters the moderation queue

Read the current requirements first: [ca.unraid.net/submit/help](https://ca.unraid.net/submit/help). XML field reference: [ca.unraid.net/submit/help/xml-field-reference](https://ca.unraid.net/submit/help/xml-field-reference).

### 2. (Optional, after the fact) open an Unraid Forum support thread

CA encourages every app to have its own forum support thread. The usual section is Docker Containers: [forums.unraid.net/forum/52-docker-containers](https://forums.unraid.net/forum/52-docker-containers/).

After opening it:
- Fill the thread URL into `ca_profile.xml`'s `<Forum>` field
- Change each template XML's `<Support>` from the GitHub Issues URL to the forum thread URL (so the "Support" button on the container page jumps to the forum)
- Commit + push — CA will pick up the change on its next refresh

Not required for initial approval; GitHub Issues is fine in the meantime.

### 3. Maintaining the templates

After approval, CA picks up Docker template changes when it next reads the repository. Follow the [official builder guide](https://ca.unraid.net/submit/help/builders) for submission and review.

- Keep each Overview detailed and in English. Verify every feature against the released Docker build, its license checks and the WebUI. Describe the hardware and account requirements for each edition. Keep screenshots and search terms in their own fields.
- Add complete English notes to [CHANGELOG.md](CHANGELOG.md) under SkyView server or SkyView-Trainer. Start each release with a level-three heading such as `### 1.0.1 (2026-12-24)`. Keep all previous entries, upgrade warnings and hardware labels. Update the trainer only when the trainer changes.
- Run `python3 scripts/check-templates.py --sync-changes` to copy the complete server history into all four server templates and the complete trainer history into its own template. The script converts headings, bold text and inline code to plain text and escapes XML characters. The default check compares every entry, including its full text. Pass `--server-version 1.0.1` with the version being released to check the newest server entry.
- Use plain text for descriptions and separate Screenshot tags for images. Place initial values in Default and leave Config elements empty. Keep the trainer token masked and blank.
- Keep the image aliases on `:latest`. Review port, mount and hardware changes against the server's Unraid Compose file. The templates use host networking and need no separate updater container.
- Check the icon, screenshots, support links, WebUI ports and container names before publishing. Run the local checks again, then use the portal's Validate and Scan on the public revision.

## License

SkyView is commercial software. The container image is free to use, but AI detection features require a license to activate — see https://yun-kan.com pricing. The Unraid XML templates in **this** repo are MIT.

---

## 简介（中文）

在 Unraid 的 Apps 中搜索 SkyView，按硬件选择一个服务端模板。CPU 版无需显卡，Intel 核显选 OpenVINO，NVIDIA 显卡选 CUDA 或 TRT。从 1.0 起，两个 NVIDIA 模板使用相同镜像。需要本地训练时可另装 SkyView-Trainer。参见[中文安装指南](https://yun-kan.com/zh-CN/docs/install-unraid)。

# <img src="https://raw.githubusercontent.com/mrtian2016/yunkan-unraid-templates/main/icon.png" width="42" height="42" alt=""> SkyView for Unraid

**Record IP cameras on your Unraid server and review an incident across cameras on one timeline.** SkyView (YunKan) is a self-hosted network video recorder (NVR) with a web interface and apps for Android and iOS. Start with two cameras for free.

[Choose a template](#choose-one-server) · [Installation guide](https://yun-kan.com/en/docs/install-unraid) · [Upgrade notes](#before-you-upgrade) · [Full release history](https://github.com/mrtian2016/yunkan-unraid-templates/blob/main/CHANGELOG.md)

![SkyView live wall showing a dog in the yard, a car in the driveway, a courier at the front door and a person in the living room](https://raw.githubusercontent.com/mrtian2016/yunkan-unraid-templates/main/screenshots/live-view.jpg)

*Live View with Pro detection enabled. The four cameras share one wall, with controls for the selected camera on the right.*

## From a live view to the clip you need

A car is in the driveway and a courier is at the front door. Did they arrive together? Open **Event Center** and select the car event. If a recording is available, choose **Jump to playback**. Put the driveway and front door on the same timeline, scrub through both views together and export the time range you need.

![Car event in SkyView showing the vehicle’s path across the driveway, the detected plate and AI tags for the scene](https://raw.githubusercontent.com/mrtian2016/yunkan-unraid-templates/main/screenshots/event-center.jpg)

*Event Center with Pro enabled. The blue line traces the car’s path. The panel on the right shows the plate reading, detection confidence and scene tags.*

- **Watch live.** Arrange your own video wall, switch between camera streams and use PTZ controls on supported cameras. The web player supports low-latency WebRTC and fallback playback, including HLS.
- **Choose what to keep.** Choose continuous or motion-triggered recording. Review footage while the current segment is still recording. Set storage limits and choose a recording location for each camera.
- **Find specific activity with Pro.** Filter events by camera and date, search by description or use a face in a photo to find a person. Draw a directional tripwire to distinguish vehicles entering the driveway from those leaving it.

## Free and Pro

| Feature | Free | Pro |
| --- | --- | --- |
| Cameras | Up to 2 | No license limit |
| Live view and local recording | Included | Included |
| Timeline playback and clip export | Included | Included |
| Motion detection and phone alerts | Included | Included |
| Local AI detection, face and plate recognition | — | Included |
| Scene descriptions, natural-language search and daily recaps | — | Included |
| Two-way audio and automatic PTZ tracking | — | On compatible cameras |
| Home Assistant, Apple Home and automation rules | — | Included |
| Cloud uploads and per-user camera access | — | Included |

[Compare plans and pricing](https://yun-kan.com/en/pricing)

### Where your data goes

Recordings can stay on your Unraid shares. With Pro, you can also upload completed segments to Google Drive, OneDrive, Dropbox, S3-compatible storage, WebDAV, Quark or 115. Shorter segments start uploading sooner.

For local scene descriptions and natural-language search, download the optional models in Settings. You can enable descriptions per camera. If you select cloud AI, SkyView sends event images to your chosen provider for analysis.

### Access and security

Protect accounts with two-step verification, manage signed-in devices or use passkeys on an HTTPS domain. For remote access, SkyView can renew HTTPS certificates automatically and update dynamic DNS for your own domain.

### Smart home integrations

- **Home Assistant** can discover cameras and event sensors through an MQTT broker. Use a detection or line crossing to trigger a notification, webhook or MQTT message.
- **Apple Home** supports H.264 cameras through HomeKit. HomeKit Secure Video saves motion clips to iCloud without audio. It requires iCloud+ and an online HomePod or Apple TV set up as a home hub.

## Choose one server

In Unraid, open **Apps**, search for **SkyView** and click **Install**. Choose one of the three options in the installer. All three share ports and default storage paths. Run only one server on a host.

| Install option | Hardware | Default container | Before you install |
| --- | --- | --- | --- |
| **Default** | CPU | `SkyView` | No GPU required. |
| **openvino** | Intel graphics | `SkyView-OpenVINO` | Check for `/dev/dri`. If missing, install Intel GPU TOP and reboot. If still unavailable, remove the device entry or choose the CPU option. |
| **nvidia** | NVIDIA GPU | `SkyView-CUDA` | Install NVIDIA Driver and verify the GPU with `nvidia-smi`. This option includes CUDA and TensorRT. |

The CPU and OpenVINO images also support Hailo accelerators with the matching host driver and device passthrough. The second app, **SkyView-Trainer**, is an optional companion for [local training](#local-training).

## Before you upgrade

**Already installed? Keep your existing container.** Use the update action for that container on the Docker tab. The new installer replaces the separate listings for new installations. You can keep SkyView, SkyView-OpenVINO, SkyView-CUDA or SkyView-TRT, including a custom name. Since 1.0 the CUDA and TRT repositories deliver the same NVIDIA build. Keep the repository you already use.

Keep your data and recording paths, read-only machine ID and product UUID mounts, GPU options and container name. For in-app updates, `SKYVIEW_SELF_CONTAINER_NAME` must match the actual container name. A catalog change on its own does not require a license transfer. Do not start a second server against the same data.

For recovery, use your saved Unraid user template and your own backups. If you previously bookmarked an individual GPU template, the [last separate templates](https://github.com/mrtian2016/yunkan-unraid-templates/tree/c2c14ee15f93a94faf94ce19d32aade5fa082c32/templates) show the original defaults. They point to `:latest` and do not include your custom settings.

> **Moving from 0.9.x to 1.0? Back up first.** Stop SkyView, copy the data directory, save important recordings separately and export any external MySQL or MariaDB database. Rolling back requires that backup. If your version is older than 0.9.49, upgrade to 0.9.65 first.

## Installation

1. **Review access.** The server reads host identifiers for licensing. The writable Docker socket lets SkyView perform in-app updates and grants control over Docker on your host, including other containers and access to host files. Grant this access only to software you trust.
2. **Choose storage.** Settings and the local database default to `/mnt/user/appdata/yunkan/data`. Recordings default to `/mnt/user/appdata/yunkan/data/recordings`. Choose a share with enough room for video.
3. **Check the container name.** If you rename it, set `SKYVIEW_SELF_CONTAINER_NAME` to match. The server uses the host time zone. Remove a legacy `TZ=Etc/UTC` override if you want local time.
4. **Click Apply, then WebUI.** Use the built-in SQLite database or connect an external MySQL or MariaDB server. Create the administrator account.
5. **Add a camera.** Discover ONVIF cameras on your LAN or enter an RTSP stream address. You can also sign in to Xiaomi Home to add supported cameras or, with Pro, import GB/T 28181 channels. Xiaomi requires internet access to verify connections and reconnections.

**Moving recordings?** To replace an existing mount, stop SkyView and copy its contents to the new host path first. To leave old footage accessible in place, keep the old mapping, add another writable mount such as `/recordings2` and select it in Storage for new recordings.

**Network access.** Host networking uses the application's ports directly. Editing port mappings in Unraid does not change the listening ports. Use TCP 23406 for the WebUI and apps, UDP 23515 for WebRTC and TCP 23880 for RTSP on the LAN. Keep internal media services private. See the [remote access guide](https://yun-kan.com/en/docs/remote-access) for viewing away from home.

## Local training

Use **SkyView-Trainer** to fine-tune the object detector on labeled images from your own cameras. You need a SkyView Pro administrator account with training enabled. The trainer needs an NVIDIA GPU and the NVIDIA Driver plugin. It can run on a different machine from the server.

1. In the main WebUI, open **Settings → Training**, enter the trainer's LAN address (for example `http://192.168.1.10:28900`), generate a token and save.
2. Paste the same token into the trainer template. Keep the HTTP service private to your LAN. If you change `TRAINER_PORT`, update the trainer address in SkyView and the Unraid WebUI link.
3. Open **Training** on the main server to check the connection, review labels, run a job and activate the resulting model. The trainer's own WebUI opens a health check. No shared folder is required.

---

[SkyView website](https://yun-kan.com/en) · [Report a template issue](https://github.com/mrtian2016/yunkan-unraid-templates/issues) · [Maintainer guide](https://github.com/mrtian2016/yunkan-unraid-templates/blob/main/MAINTAINERS.md)

SkyView is commercial software with a free edition. The [MIT license](https://github.com/mrtian2016/yunkan-unraid-templates/blob/main/LICENSE) covers the Unraid templates in this repository.

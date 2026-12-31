# SkyView for Unraid — release notes

These notes cover the server templates and the [optional trainer](#skyview-trainer). Hardware labels identify notes specific to a template at the time of release. Since 1.0, SkyView-CUDA and SkyView-TRT use the same NVIDIA image.

## SkyView server

### 1.0.4 (2026-12-31)

⚠️ **Back up before upgrading from 0.9.x.** Stop SkyView, back up the data directory (settings and database), and save important recordings separately. If MySQL or MariaDB is used, export the database as well. Returning to 0.9.x requires restoring the pre-upgrade backup. Versions earlier than 0.9.49 must be updated to 0.9.65 first.

**New**

- Recording length before and after events: the footage kept before and after an event in motion recording can be set separately under Storage and Recording, from 0 to 300 seconds. The defaults are 35 seconds before and 30 seconds after an event.
- Playback protocol selection: the playback protocol for live video can be selected manually in live view, bird's-eye view and playback.
- Assigning unrecognized pets (Pro): the pet shown in unrecognized footage can be confirmed directly on the Pets page.

**Improved**

- Consecutive motion recordings are merged: consecutive footage from the same activity is saved as one file, and events that follow each other closely are kept in the same recording. Each file covers about 5 minutes; longer activity continues in the next file without a gap.
- Motion recording triggers: movement in place, such as leaves or curtains, no longer keeps recording active.
- Recording length for camera-side alarms: footage is kept for the actual duration of alarms reported by Hikvision, Dahua, TP-Link VIGI and ONVIF cameras.
- Motion recording notice: the dashboard displays a notice when footage is continuously kept because of a detection problem.
- Log entries for manual deletion: the system log records the account, cameras, time range and number of items when recordings are deleted or files are cleaned up manually.

**Fixed**

- Motion recording kept footage without events: fixed an issue where cameras without local detection continuously kept footage when no events occurred.
- Missing motion recordings: fixed an issue where some footage was not kept when the event cooldown was long or an event lasted a long time.
- Cleanup exceeding the confirmed items: fixed an issue where cleaning up missing records and unregistered recordings could affect more items than those confirmed.
- Inaccurate test notification result: fixed an issue where success was reported although no phone received the notification.
- Long wait when disabling a camera: fixed an issue where disabling a camera while it was connecting might not complete.
- Display issues when exporting recordings on the desktop interface: fixed the transparent export panel and covered timeline controls.

**Before you upgrade**

- When upgrading from 1.0.2 or earlier, the database is updated during the first start, which takes longer with a large number of events. Do not restart or power off the device during this process.

### 1.0.3 (2026-12-30)

⚠️ **Back up before upgrading from 0.9.x.** Stop SkyView, back up the data directory (settings and database), and save important recordings separately. If MySQL or MariaDB is used, export the database as well. Returning to 0.9.x requires restoring the pre-upgrade backup. Versions earlier than 0.9.49 must be updated to 0.9.65 first.

**New**

- Pet recaps (Pro): compiles the cats, dogs and birds detected during the day into a recap with selected short clips. Earlier recaps can be browsed and reminders can be set. Pet recaps and the pet library are combined under a single Pets entry.
- Pet profile management: pets can be archived and restored, merge results can be previewed, and pets can be assigned directly from recap footage.
- Fisheye correction: corrects distortion in fisheye camera images, with multiple view modes and support for panning and zooming. Available in live view, playback, events and snapshots.
- Detection for ceiling-mounted fisheye cameras (Pro): images can be corrected before people and objects are detected, and zone evaluation is based on where a person is standing. Fall detection is not supported on these cameras.
- PostgreSQL support: PostgreSQL can be selected during initial setup, and existing SQLite databases can be migrated to PostgreSQL in Settings.
- Search by name: people can be searched by name in the event center.

**Improved**

- Camera editing improvements: settings are grouped into Basics, Connection, Picture, Recording, Detection and PTZ, and connection changes can be tested before saving.
- Fewer camera connections: only one connection is established to cameras without a sub-stream address.

**Fixed**

- No audio in recordings from some cameras: fixed missing audio on cameras whose audio arrives later than the video and on cameras that use MP2 audio. Applies to new recordings.
- Connection interrupted while adding a camera: fixed an issue where some cameras closed the connection and could not be added. Interrupted connections are now retried automatically.
- Black screen when playing back the latest recordings: fixed an issue where video could not be played when the camera audio was interrupted or delayed.
- Recording failure when a camera is re-enabled immediately after being disabled: fixed an issue where recording did not resume.
- Online updates incorrectly reported as failed with large databases: fixed an issue where a lengthy database update timed out and the system reverted to the previous version.
- No video after double-clicking a live view: fixed an issue where the selected camera was not displayed in the enlarged view.
- Incomplete portrait snapshots in event details on the desktop interface: fixed incomplete snapshots and incorrectly positioned detection boxes.

**Before you upgrade**

- The database is updated during the first start after the upgrade, which takes longer with a large number of events. Do not restart or power off the device during this process.
- If MySQL or MariaDB is used, export the database before upgrading.

### 1.0.2 (2026-12-25)

⚠️ **Upgrading from 0.9.x? Back up first.** Stop SkyView, copy the data directory (settings and database) and save important recordings separately. If you use MySQL or MariaDB, export that database too. To go back to 0.9.x, you must restore the pre-upgrade backup. If you run a version older than 0.9.49, update to 0.9.65 first.

**New**

- Upload recordings to Google Drive (Pro). Open the address shown in the WebUI on any device and enter the code to sign in.
- SkyView now reminds you to turn on detection when a camera is set to record on motion but detection is off.

**Improved**

- Lingering and empty-zone notifications include a picture from that moment. For channels that send text only by default, such as WeCom, turn on “Attach event snapshot” in the rule.
- Lingering rules time each subject separately. A rule that covers only pets no longer fires when a person stays in the zone.
- Package detection rests while the scene is unchanged. A package that appears without causing any motion may be reported about 10 minutes later.
- Notifications, automations and Home Assistant states update about 1.5 seconds sooner on average.
- When a Pro license expires, new recordings stay on local storage instead of being uploaded. Uploads resume for new recordings after you renew.

**Fixed**

- Motion recording keeps only footage with events, plus the moments just before and after. Motion outside your detection zones no longer triggers recording.
- Swaying leaves or people walking into view no longer flood the event list with lighting changes. A change must last 30 seconds to count and still works in automations.
- Upgrading from 0.9.x with MySQL or MariaDB no longer causes repeated restarts on some databases.
- Home Assistant shows the correct time for the latest event when its time zone differs from the server's.
- With AI descriptions turned off, event searches no longer send your search terms to the cloud AI provider.

**Before you upgrade**

- The GB28181 setup page and playback from GB28181 devices now require Pro. Live view and recording for GB28181 cameras you have already added are not affected.

### 1.0.1 (2026-12-24)

⚠️ **Upgrading from 0.9.x? Back up first.** Stop SkyView, copy the data directory (settings and database) and save important recordings separately. If you use MySQL or MariaDB, export that database too. To go back to 0.9.x, you must restore the pre-upgrade backup. If you run a version older than 0.9.49, update to 0.9.65 first.

**New**

- A command-line tool lets you inspect and correct SkyView data. It opens in read-only mode, shows how many records a change would affect, creates a backup and asks for confirmation before saving.

**Improved**

- Daily recaps now default to 22:30 instead of 23:50. Custom schedules stay unchanged.

**Fixed**

- GB28181 cameras carried over from 0.9.x stream again. If you already upgraded to 1.0.0, you can keep your existing camera entries.
- Multiple GB28181 streams are less likely to drop over UDP. If a stream stops, SkyView automatically reconnects over TCP.
- Lighting and weather events now show their names and icons in the event list.
- The storage page no longer labels other cloud services as 115.
- Monitoring tools and scripts can reach the home page again.

### 1.0.0 (2026-12-24)

⚠️ **Back up before upgrading.** This release replaces the server. Stop SkyView, copy the data directory and save important recordings separately. Export any MySQL or MariaDB database too. Rolling back requires the backup you made before upgrading.

**New**

- Rotate the main and secondary streams independently. Live view, playback, snapshots, detection zones, AI analysis and exported clips follow the rotation. Direct downloads keep the original orientation. Mobile rotation requires Android 1.0.0 and is not yet available on iOS.
- Choose a recording location during setup or change it later, including per camera. Existing footage stays in place.
- Upload recordings to Quark, OneDrive, Dropbox, S3-compatible storage or WebDAV in addition to 115.
- Enter your six-digit 115 security code to remove deleted recordings from the 115 recycle bin as well.
- Set continuous recording segments to any length from one minute to one hour in the WebUI.
- Enable AI summaries per camera. Turning them off preserves existing descriptions.
- Dynamic DNS keeps your domain up to date when your public IP address changes.
- Get an optional daily recap on your phone when SkyView spots a stranger, a package, a fall or another event worth reviewing.
- Read automation notifications in one inbox with an unread count.
- Review signed-in devices and sign out one or all of them remotely.

**Improved**

- In a five-camera test with full-resolution AI detection on all main streams, average CPU usage dropped from 2.8 to 1.7 cores (40%) and peak usage from 3.5 to 1.9 cores (46%). Average memory use fell from 3.3 to 1.7 GB and peak use from 3.5 to 1.8 GB (both 48%). Results vary with camera count, video quality and settings.
- Play the current recording from the start of the segment while it is still being recorded.
- Search recordings, download several clips at once and switch between local and cloud storage in the file manager.
- SkyView waits for a stable license plate reading before displaying it or sending an alert.
- When faces are hidden, visits require a closer visual match before SkyView groups them under the same person.
- Visit summaries now explain failures such as low credit, an invalid key or a busy service and suggest what to do.
- Home Assistant entities become unavailable when SkyView disconnects. MQTT now supports TLS.
- Uploads pause with a warning when 115 refuses writes and resume automatically when it recovers.
- Bad data from one Xiaomi camera no longer disconnects the others. Brief network congestion causes fewer reconnects.
- Before you delete a zone or tripwire, SkyView lists the automations that use it.

**Fixed**

- Deleting a day of recordings with a storage filter now affects only the selected location.
- Automatic cleanup on nearly full Btrfs volumes stops as soon as it frees enough space.
- People, pets, visits and recording health now respect each user's camera permissions.
- License plate rules trigger again and can include the plate number in messages.
- Deleting or merging a person now updates the associated visits.
- New cameras remember when you turn off offline alerts.

**Upgrade notes**

- You can upgrade directly from 0.9.49 or later. From older releases, upgrade to 0.9.65 first.
- You may need to sign in again on phones, browsers and displays. Existing two-step verification stays in place.
- Update your mobile app to see the current recording before the segment ends.
- SkyView imports `config.toml` once during the upgrade. Make future changes in Settings.
- Continuous recording now defaults to 30-minute segments unless you already set the length. Uploads start when a segment closes. Choose shorter segments for faster uploads.

**CUDA / TRT**

- AI detection currently uses only one GPU on systems with multiple NVIDIA cards.

### 0.9.65 (2026-12-17)

- Search events in plain language as soon as the AI summary model finishes downloading. No restart is needed.
- Home Assistant snapshot links now follow the live token lifetime (24 hours by default), renew automatically and show the latest snapshot after either service restarts.
- ⚠️ In Link mode, renewal changes the image entity's last update time even without a new event (about every 18 hours by default). Check automations that react to entity updates.
- Update to Android 0.9.65 to pinch, pan and double-tap live video on the playback page in portrait or full screen.

**CUDA / TRT**

- AI summaries release GPU memory after use. Set a VRAM limit in Settings → AI Summaries when sharing the GPU. If high precision exceeds the available memory, SkyView retries at a lower precision.

### 0.9.63 (2026-12-07)

- Frozen live streams reconnect automatically after a brief camera or network outage. On Android, update to 0.9.63.
- Edit stream addresses generated by camera brand presets.
- Override an incorrect ONVIF stream address while keeping ONVIF PTZ controls.
- Add ONVIF connection details alongside a manual stream address. Edit both later or clear an unused secondary stream.
- SkyView now checks ONVIF connectivity before saving. Leave those fields blank if you do not use ONVIF.

### 0.9.62 (2026-11-30)

- Hailo detection no longer stops every few minutes or appears to lose its Pro license. No reactivation is required.
- On Intel systems with GPU virtualization (SR-IOV), SkyView tries each device to find a working hardware decoder.
- More Intel and NVIDIA GPUs now qualify for hardware decoding. SkyView retries a stalled GPU in the background and switches back when it recovers.

### 0.9.61 (2026-11-26)

- Fall detection keeps looking where a person went down, even if the camera loses sight of them. If resting in bed or on a sofa triggers alerts, turn off continued tracking in the fall detection settings.
- People outside a detection zone no longer trigger events when a railing or pet partly obscures them.
- Update to Android 0.9.61 to fix playback hanging when accessing local recordings over a forwarded HTTP port.

**CPU / OpenVINO**

- Hailo accelerators now support gesture, face and fall detection. View load and temperature on the Performance page.
- Unraid troubleshooting tips now explain how to install the Hailo driver, pass the card to the container and reserve enough memory at boot.

### 0.9.60 (2026-11-18)

- When 115 runs low on space, SkyView removes the oldest recordings first and skips events marked Keep. If unrelated files occupy most of the space, you get a warning instead.
- Set separate storage limits for local recordings and 115.
- Local copies kept after upload now count toward the local quota and rotate out as the disk fills.
- AI detection starts sooner on hard drives because restarts no longer scan every recording and snapshot.
- Run a manual check for orphaned recordings under Storage Maintenance. SkyView warns about unusually high counts and automatically cleans up files left by deleted cameras.
- Multi-camera detection uses less CPU and skips redundant checks in areas with constant movement but no detections.
- Two-way audio now works on older TP-Link TL-IPC cameras such as the TL-IPC44AW-COLOR.
- The camera audio page warns when a camera lacks a usable speaker channel.
- Offline cameras no longer send repeated detection alerts. Detection resumes as soon as the camera returns.

### 0.9.59 (2026-11-10)

- You can hear the scene while speaking through a TP-Link camera.
- Push-to-talk audio works again on affected Dahua cameras in the mobile app and WebUI.

### 0.9.58 (2026-11-04)

- G.711 cameras resume recording as soon as the connection recovers, closing gaps that could previously last several minutes.
- Fixed silent announcements, previews and automated voice messages on some Dahua cameras and rebranded models.
- Activate a new key after a license expires or replace an active key early under Settings → License.
- SkyView checks previously unavailable Xiaomi secondary streams again after upgrading. This may interrupt recording for a few seconds. Affected main streams now use the highest available resolution without re-adding the camera.

### 0.9.57 (2026-11-03)

- Filter events by date or date range in either web interface. Combine dates with camera filters, text searches or face searches.
- Uploads to 115 recover automatically when a completed upload is missing its file details. The local copy stays safe during retries.
- Xiaomi cameras use a lower-resolution stream for AI when available. A one-time check on existing cameras may briefly interrupt recording. Resolution changes no longer corrupt detection images.
- Voice announcements retry after temporary network failures.

**CPU**

- Intel graphics can keep decoding through more stream errors and retry with a more compatible hardware mode.

**OpenVINO**

- Automatic inference now uses a faster CPU path, improving detection speed by 1.2–4 times in tests. Resource checks show where detection runs. If acceleration fails to start, detection continues on the CPU.
- Intel graphics can keep decoding through more stream errors and retry with a more compatible hardware mode.

**CUDA**

- If GPU inference fails to start, detection continues on the CPU.

### 0.9.56 (2026-10-28)

- Add supported Xiaomi or Mi Home cameras directly. Scan the sign-in code with Xiaomi Home and select your cameras. Live view, recording, detection, PTZ and talkback are available on supported models. Authentication requires internet access. Watching in Xiaomi Home may briefly interrupt SkyView on cameras limited to one connection.
- Pro administrators can upload a photo, select a face and play back matching events. SkyView discards the search photo after use.
- Lower latency in live view, especially when muted. G.711 audio no longer delays video on affected cameras. Camera previews now have a mute button.
- Links from the pet library and other pages find older events correctly. Saving annotations updates the queue count and loads the next batch automatically.

### 0.9.55 (2026-10-18)

- Restored camera announcements and automated speech after a change to the speech service. Two-way audio was unaffected.
- ⚠️ **Low disk space can override retention.** With about an hour of space left (roughly 2–3% of the disk), SkyView deletes the oldest recordings even if other apps filled the disk. In critical conditions this can include recordings awaiting upload and events marked Keep. Set a recording quota on shared disks.
- Mark events as Keep to protect their recordings from routine cleanup. You can also set a separate retention period for event recordings.
- Storage estimates how long recordings will last and suggests a quota. Camera settings show daily usage and estimated retention.
- The pet review queue groups up to 600 candidates per camera. Clear one camera or all, merge suggestions with known pets and restore dismissed suggestions if needed.
- Fixed license plate automation triggers and a blank progress banner during model activation.

### 0.9.54 (2026-10-12)

- **Mobile notifications now use end-to-end encryption per device.** Update the mobile app to 0.9.54 to read notification content. Older apps show a generic alert unless you explicitly enable plaintext delivery for older clients in Settings → Notifications.
- An inaccurate NAS clock no longer silently stops mobile notifications.
- When a face is hidden, SkyView can suggest a visitor's identity using clothing, build, timing, direction and license plates. Review the evidence, correct guesses, assign family roles and trigger automations by person or visitor type.
- Detection settings now group common controls into 25 cards with sensitivity presets. Expert mode keeps the detailed controls available.
- Name unclassified faces, adjust web text size, capture playback screenshots and clear the annotation queue.
- SkyView restores missing entries for intact recordings, checks for gaps and removes unused event snapshots.
- Restored snapshots on generic ONVIF and TP-Link VIGI cameras and fixed face and pet photo enrollment on some NAS systems.
- Added person, vehicle and animal notification templates, line-crossing subscriptions and localized default rule names.
- New installations default to a lighter detection stream. Upgrades keep your selection.

### 0.9.53 (2026-09-08)

- Set up two-step verification with an authenticator app and ten recovery codes. Administrators can reset it for other users.
- Sign in with passkeys over HTTPS or set up single sign-on with providers such as Authentik, Keycloak and Microsoft.
- Scan a QR code to approve web sign-ins on your phone. Check the device, address and network before approving. Rejecting an unfamiliar request locks the account for 15 minutes. Two-step verification also supports number matching.
- Integrations such as Home Assistant can request their own access tokens. All users can create API tokens and administrators can review and revoke them per user.
- Hide detection boxes and pose overlays independently on notification, webhook and Home Assistant images.
- Objects near the lens are less likely to cause false fall alerts.
- Sign-in prompts show the real source address during single-port remote access. Logs now include detection scores. Improved French, Japanese and Traditional Chinese wording.
- On Android, rearrange and resize home tiles in one to three columns per account. The sign-in page supports two-step verification and single sign-on.

### 0.9.52 (2026-09-04)

- A sole administrator can reset a forgotten password or re-enable the account from the Unraid terminal with `docker exec -it CONTAINER skyview-reset-password --user admin`. Replace CONTAINER with the name shown on the Docker tab and use your own administrator name. Enter the new password at the prompts. Fixed an issue that dropped the first typed characters.
- Partially hidden people sitting at low tables no longer trigger repeated fall alerts.
- Updated notification wording in Traditional Chinese for Taiwan, Hong Kong and Macao.

### 0.9.51 (2026-09-03)

- Bot messages that use the event description wait for AI results before sending (about 15 seconds locally or 60 seconds in the cloud by default). After the timeout they go out without the description. Other actions, push notifications and announcements still run immediately. Cloud requests now run in parallel.
- Desktop event banners move out of the way of window controls.
- Sitting still or leaning over a desk for long periods is less likely to trigger a false fall alert.

### 0.9.50 (2026-09-03)

- Configure notification channels once and reuse them in automations. Existing DingTalk, WeCom, Feishu and Bark actions migrate automatically. Channels in use are protected from deletion.
- Improved detection of people lying curled up on their side for about three seconds while ignoring brief bends.
- The update page directs users of managed containers to their platform's own update controls.

### 0.9.49 (2026-09-02)

- Embed annotated snapshots in webhook and MQTT messages, attach images to WeCom alerts or include snapshot links in bot messages.
- Bed and sofa exclusions now apply to automated webhooks and bot alerts. Messages that use fall summaries wait up to ten seconds for the review.
- Reorder cameras on the management page without changing the video wall or mobile home screen.
- The service status shows Starting while AI models load.
- Fixed features stuck on standby when the disk filled up. Resume All now retries cameras immediately, even during a retry delay.
- Select and copy summaries, stream addresses and logs in the desktop web interface.

### 0.9.48 (2026-09-02)

- Bed and sofa exclusions now apply to browser and desktop alerts. Inconclusive or failed reviews still send alerts.
- Fall summaries now describe the scene without mentioning the annotation box.
- After a stream interruption, SkyView periodically retries hardware decoding so CPU usage can return to normal without a restart.

### 0.9.47 (2026-09-01)

- Fall reviews now appear in event summaries on mobile, web and Home Assistant. Reviews follow the person who triggered the alert and better distinguish crouching from bending.
- Brief bends by toddlers no longer trigger fall alerts. Without a clear downward movement, detection waits for about ten seconds of lying down.
- Test a local or cloud AI connection from Settings and see the response time and sample reply.
- Added fall review and WebRTC IPv6 controls to the desktop control panel.

### 0.9.46 (2026-09-01)

- Optional cloud AI reviews suspected falls. You can suppress notifications for confirmed bed or sofa cases. Alerts still go out when review is unavailable or uncertain.
- Event details show which fall exclusion zones were loaded and whether the detected position matched.
- Fixed new MySQL installations, repeated restarts during database outages, redirect loops from NAS dashboards and setup hanging after a reinstall.
- Import offline AI summary models from the WebUI. Incompatible packages are rejected before they can overwrite an installed model.

### 0.9.45 (2026-08-31)

- Brief tracking gaps no longer restart the fall timer. If someone gets up and falls again, SkyView records a new event.
- Improved detection of falls behind furniture when the lower body is hidden.
- SkyView can detect someone already lying down at startup or on entering the frame, including head-on views.
- Toddlers lying flat for a sustained period can trigger an alert. Crawling and squatting remain excluded.
- Fixed missed falls onto the knees and added diagnostic details to exported logs.

### 0.9.44

- **Falls are judged on several signals together** -- this used to be a chain of conditions that all had to hold, and missing any one meant no alert at all. One of them was "we saw this person standing before they went down", which is unavailable in very ordinary situations: someone passes behind furniture and reappears, the system has just restarted, or the person crawls in from outside the frame. Several signals are now weighed together, so one missing piece only lowers the confidence instead of silencing the alert.
- **The alert image is the moment of the fall** -- the picture used to be taken when the alert was sent, by which point the person may have got up and walked off. It is now the frame the judgement was made on.
- **Event images show the person's posture** -- head, limbs and torso are drawn on fall events, so you can tell at a glance whether the system read the scene correctly.
- **Sofas and beds can be excluded from fall alerts** -- detection areas gained a "fall-ignore area": falls are not reported inside it, but people are still detected and faces still recognised. Be careful on beds: someone who rolls into the gap between bed and wall may still count as on the bed.
- **The default alerts more readily than before** -- for rooms where people lie down to rest, draw a fall-ignore area or switch the sensitivity to Low.

### 0.9.43

- **Another class of missed falls fixed** -- the previous release only addressed part of this: when the camera is mounted high and someone falls towards it (the most common way people go down in a hallway or corridor) the system still did not recognise it, because a person lying that way looks just as upright in the picture as someone standing. The model that recognises a fallen posture has been replaced, and a fallback that does not depend on posture was added -- if a person's height in the picture collapses and stays down, you get an alert even when the posture cannot be made out.
- **Fall settings are down to a single sensitivity** -- there used to be five numbers here, none of which could be judged by feel, and setting one of them too high stopped fall alerts from ever firing. Now there is just High and Low.
- **The default is High, so it alerts more readily than before** -- you get an alert whenever someone is on the floor and stays there, even if the fall itself was not caught, because that moment is often hidden by furniture or over between two checks. If it is too chatty (a bedroom camera that sees someone lying in bed, for example), switch the sensitivity to Low.
- **NVIDIA graphics users**: after upgrading, run the acceleration step in settings once more, otherwise fall recognition temporarily falls back to a slower path.
- **Desktop and classic views no longer disagree about your settings** -- the desktop view could show detection features as enabled while the classic view showed them off.
- **The "test" button in automations** no longer sends a message word-for-word identical to notifications you had already received.

### 0.9.42

- **Fall alerts actually work now** -- previously, even with fall detection switched on, it almost never triggered because the way a fall was judged broke down on real camera footage. If you had it enabled but never received an alert, it works after upgrading.
- **Do Not Disturb no longer swallows fall alerts** -- falls were meant to come through during quiet hours but were being silenced along with everything else, and a fall while getting up at night is exactly the most common case. All other alert types still respect your Do Not Disturb settings.
- **Packages at your door stop re-alerting** -- a parcel sitting untouched could previously generate hundreds of "delivered" and "taken" alerts in a single day. It now also considers whether anyone actually passed by and whether that part of the picture really changed.
- **New automation actions: DingTalk, WeCom, Feishu/Lark and Bark** -- pick one, paste the bot address and type the message; no more hand-written JSON. Failed deliveries come back with a plain-language reason instead of a bare failure.
- **Editing device settings on the web is safer** -- saving one setting could overwrite settings that had just been changed elsewhere (your phone, another tab) back to their old values, for example recording mode silently reverting to "motion only". Only the fields you actually changed are submitted now.
- **More stable AI detection and faster snapshots on older Intel integrated graphics** -- on J4125, J4105, N5105 and UHD 630-era chips the system used to enable hardware decoding, but on those chips it is actually slower than plain software decoding, which kept interrupting AI detection and slowed snapshots. It now measures both once at startup and picks whichever is genuinely faster. Newer chips (N100, N305, Iris Xe) are unaffected and keep their existing acceleration.

**OpenVINO**

- **Compute driver restored for 6th-10th gen Core, Apollo Lake and Gemini Lake integrated graphics** -- these chips could not be enumerated for inference since 0.9.31; the official legacy driver is bundled again.

**CUDA / TRT**

- **NVIDIA TensorRT users: pose and fall detection were completely non-functional and have been fixed** -- if you accelerated the pose model on the TensorRT page, every inference failed on a dtype mismatch and silently produced nothing.

### 0.9.41

- **Packages at your door are picked up more often** -- deliveries left at the door were frequently missed before; this round of tuning noticeably improves the hit rate. Some camera angles and lower-quality streams will still miss them, and we are continuing to work on it.
- **Fewer people mistaken for pets** -- on overhead-angle cameras (hallways, entryways) a person bending or crouching was often labelled a cat or dog; this round reduces those mix-ups, and cats being called dogs happens less often too. Recognition is still being refined.
- **Voice announcements work again** -- the spoken announcements in automation rules and the "Test voice announcement" button used to fail; an existing rule that never spoke simply starts working after the upgrade, with no reconfiguration.
- **Exported recordings show download progress** -- mobile, web and desktop now show a progress bar and downloaded size while a download runs; previously nothing on screen changed after tapping Download.
- **Embed it in the Home Assistant sidebar** -- optional toggle in settings, used together with the SkyView HA integration.

### 0.9.40

- **Leaner, steadier AI detection** -- same all-cameras HD detection at noticeably lower load, with unchanged quality and frame rate.
- **No more periodic stutter on flaky cameras** -- cameras on shaky networks recover detection in place, without interrupting or flooding the logs.
- **More accurate event timing** -- event and trajectory timestamps now line up with the recording.
- **Set camera lights to auto/on/off** -- supported cameras (Hikvision, Dahua, Reolink, TP-Link) expose their supplemental light in settings; AI summaries gain adjustable detail and optional cloud deep analysis.
- **TP-Link home cameras (TL-IPC) now supported.**
- **Fixes** -- Hikvision IR-only light control, desktop "Go to settings" navigation, event thumbnail aspect ratio, curly quotes on non-Chinese UIs, and upgrade guidance when the docker socket isn't mounted.

### 0.9.39

- **Basic motion detection on the free tier** -- motion detection and push notifications now work without a paid license; the settings pages clearly mark what is free and what needs an upgrade.
- **The live wall remembers where you put each camera** -- manually arranged grid positions are saved, and each grid size keeps its own arrangement.
- **The AI summary failure alert can be switched off** -- summaries keep retrying on their own and missed events are filled in once the service recovers.
- **Fixed a false alarm when saving the remote-access port** -- the port actually worked; only the message was wrong.

### 0.9.38

- **Live video starts much faster on phones away from home** -- iPhones often took ten seconds or more to show a picture (Android was quick); now it appears within a few seconds.
- **Settings toggles can be switched off again** -- "IPv6 direct connection" and "automatic HTTPS certificate" could previously only be turned on: the switch showed off and saving reported success, but they stayed on.

### 0.9.37

- **Recognizes your own pets** -- add your cats and dogs and events name the individual animal, with a timeline of where it went during the day, the spots it favors, and a one-line daily recap. Off by default.
- **See who visited and where they went** -- the same person appearing on several cameras is merged into a single visit; open it to see which lenses they passed in order, or have SkyView sum up the visit in a sentence.
- **A paragraph a day on how things went** -- strangers, packages and falls lead the recap, routine activity is summed up in a line, and a quiet day simply says there was nothing of note. One per day for the whole home. Off by default.
- **Movement trails on events** -- the event picture now draws the path the subject took: where they came from, where they went, where they lingered.
- **Replay the moment right in the event** -- the event detail plays those few seconds directly, with detection boxes following the action, instead of sending you to the playback timeline.
- **HTTPS certificates are issued automatically** -- enter your own domain and SkyView handles issuance and renewal. Port 80 does not need to be open, and 8 DNS providers are supported. Certificates you installed by hand are left untouched. Remote access now needs only one forwarded port, or none at all with IPv6.
- **More accurate recognition** -- the recognition model has been replaced across the board: the false alert rate on the same real-world footage drops from 27% to 9%, with a new "highest accuracy" tier for discrete graphics cards. Sheep, cattle and horses are no longer reported as birds.
- **Packages are recognized even sitting still** -- previously a package was lost once it stopped moving, and thirty seconds later it was falsely reported as taken. Off by default.
- **Push notifications carry the picture** -- the notification shows the subject directly, and the AI summary is folded into that same notification once ready.
- **Talk through the camera from the live view** -- type a message and the camera's speaker announces it.
- **Other improvements and fixes** -- loitering alerts can skip people you already know; snapshots export in bulk; the event timeline is color-coded by category. Fixes include PTZ cameras panning on a cycle with nobody present, choppy two-way audio on recent TP-Link firmware, a license wrongly reported as revoked when the device clock is off, blurry zoom in the labeling workspace, and a crash on the Pets page.
- **UPGRADE NOTE** -- MySQL / MariaDB users: the first startup upgrades one recording table automatically. With a large recording history this takes a few minutes during which the web interface is unavailable; please do not restart midway. It happens only once. SQLite installations are unaffected. If you have trained a custom recognition model, the built-in category system has been updated, so older custom models are marked outdated and SkyView falls back to the built-in model -- retraining once restores it.

### 0.9.36

- **Live streams can be consumed over RTSP by third-party software** such as Home Assistant or go2rtc -- sub-second latency, no segmenting, and the live address published to Home Assistant carries it too. Authentication works exactly as before.
- **Far fewer false motion alerts, automatic with nothing to tune** -- shadows and light spots, swaying foliage and rippling water, the timestamp overlay burned into the picture, insects flying close to the lens at night, and the moment the camera switches to night vision are each handled now, while someone walking past with a flashlight still triggers an alert as it should. Detection boxes hug the real subject too, and stray fragments from reflections no longer get a box of their own.
- **Fall detection fixed** -- the path that judged the drop leading to a fall had never actually worked, so real falls often went unreported. UPGRADE NOTE: the separate "Pose detection" and "Fall detection" switches are now a single switch, migrated from your existing state; nothing you had disabled gets turned back on for you.
- **No more "not a single event" while someone is active at home** -- events now keep coming at a steady pace (every 30 seconds by default) while activity continues.
- **H.265 (HEVC) cameras are no longer transcoded to H.264 on the server** -- transcoding permanently occupies one of your graphics card's video encoding channels, so several H.265 cameras viewed at once crowd each other out. SkyView now serves the original video as-is; the mobile apps, Safari and any Chrome / Edge with hardware decoding play H.265 natively. A handful of older browsers without H.265 support can no longer view these cameras on the web.
- **Three PTZ fixes** -- direction keys that did nothing at all on some multi-stream cameras now work, the 300 empty factory presets shipped by Hikvision and others are filtered out, and firmware with no preset feature is no longer reported as a fault.
- **Resource usage** -- face recognition, AI summaries, HomeKit and the GB/T integration truly stop using memory when switched off (from 100-130 MB down to about 16 MB standby, back within 5 seconds). A new self-check also compares your acceleration settings against what is actually in effect, with guidance for each mismatch.
- **Other fixes** -- AI semantic search now states why it is unavailable instead of silently falling back to keyword matching; cameras whose stream vanished and whose recording stopped silently are fixed; and the log center no longer becomes permanently unusable after prolonged use.

### 0.9.35

- **Camera-side detection events now work with any ONVIF camera** -- previously limited to Hikvision, Dahua and Reolink brand APIs. Switch the event source to "Camera" under Cameras / Edit / Camera-side events and the camera's own motion or person detection triggers SkyView events, recordings and alerts, using none of the host's computing power.
- **New TP-Link VIGI series support** -- person, motion, tampering, line crossing and area intrusion events plug straight in, with a VIGI brand tile in the add-camera wizard. Also a new "audio anomaly" event category (glass breaking, screaming), kept separate from "crying" so automation rules can react to each differently.
- **Two-way talk comes to domestic TP-Link (TL-IPC) cameras** -- these cameras have no public talk interface, so two-way talk was previously unavailable; push-to-talk and automated voice announcements now work, verified on real hardware (their PTZ and other abilities were already supported).
- **Two PTZ fixes for every brand** -- cameras added via a brand template or plain RTSP address now have PTZ at all (previously only ONVIF-wizard cameras did), and click-to-aim is no longer wrongly disabled on cameras that never declared their abilities.
- **Two-way talk compatibility fix** -- some strict camera firmware silently rejected SkyView's talk audio; affected cameras can talk again.
- **"Timestamp repair" upgraded** -- cameras that still dropped frames with the 0.9.34 switch (the Tapo C325WB, for example) are now truly fixed at the source. The switch keeps its name and place; cameras that already have it on pick up the new behavior automatically.
- **Existing cameras pick up new abilities without being re-added** -- switching the event source to "Camera" re-probes the camera on the spot and explains clearly when something is genuinely unsupported.
- **Clear diagnosis when the integrated GPU cannot be selected for AI detection** -- SkyView now states plainly when the GPU has not been passed through to the container and shows how to fix it; unavailable options are greyed out with a reason.

### 0.9.34

- **New "Timestamp repair" switch fixes dropped frames, artifacts and a misaligned timeline on certain cameras** -- a few cameras (TP-Link's Tapo C325WB, for example) send out-of-order time markers, so recorded clips lose a large share of their frames, show smearing and blocky artifacts, and the playback scrubber does not line up. Turn on Timestamp repair under Cameras / Edit / Connection and SkyView rebuilds the time markers from when each frame actually arrives. Off by default; enabling it briefly reconnects that camera.
- **Fixed detection boxes and "crop to the main target" on event images going dead after a while** -- the event images served to Home Assistant, and snapshot previews in push notifications, only drew boxes and applied cropping during a short window right after the event, which is almost never when you actually look at them. Now fixed for good; the Home Assistant integration itself needs no update.
- **AI summaries fall back to the CPU automatically when a GPU cannot run them, instead of staying "Stopped"** -- with some card and driver combinations, loading the AI summary model crashed the service into a restart loop. SkyView now recognizes the crash loop, temporarily switches to the CPU (your chosen graphics card setting is left untouched) and retries the GPU a day later.
- **Fixed the AI summary hardware picker snapping back to "Auto"** -- the setting was saved and active the whole time; only the display was wrong.
- **Recording export errors now follow your interface language** -- English, Japanese, French and Traditional Chinese users no longer see Chinese error text when an export or timelapse fails.
- **Fixed portrait cameras being cropped in the Android playback screen's live view** -- 9:16 cameras now show the full image at the correct aspect ratio.

### 0.9.33

- **Fixed the labeling view freezing on "Save and next"** -- in the training labeling workbench, saving the current image and moving to the next could make the whole picture disappear leaving just a spinner, with boxes undrawable and only a page reload to recover. Easy to hit when labeling many images in a row. Your labels were always saved correctly -- nothing was lost, only the display of the next image was stuck.
- **Fixed overlapping text on the "AI detection tasks" dashboard card** -- the "events in 24h" number could collide with the labels above and below it when a camera was running and showing weather info. The layout now gives the number and the labels their own space.

### 0.9.32

- **AI summaries move to a new model that reads images far better** -- one model now writes English and Chinese directly, replacing the old "describe in English, then translate" two-step. Judged across 31 real event snapshots it won 6, lost 1 and tied 1; the local model count drops from 4 to 2.
- **Home Assistant event images now actually show detection boxes** -- the integration's image entity requested annotated snapshots but the boxes were never drawn; now fixed. The box style was reworked at the same time (complete rectangles, black-on-white labels, larger default font), and a new "crop to the main target" option makes notification previews tighter.
- **Drag video wall tiles to rearrange them** -- drop a tile on another to swap the two, or on an empty cell to move it there; streams keep playing with no reconnect and the new layout is remembered.
- **Redesigned desktop notifications** -- event banners carrying the snapshot and AI summary that open the right window inside the desktop, action feedback moved to the bottom center, "Do not disturb for 1 hour", and a labeling focus mode that restores when you leave.
- **Bulk actions for "To confirm" faces** -- select many at once and either Delete or Never show again, instead of opening each one.
- **Fixed "parameter error" when signing in to 115 Cloud by QR code**, and uploads still failing after re-login until SkyView was restarted.

**CPU**

- **UPGRADE NOTE -- read this if you use the "local model" for AI summaries** -- the old and new models are not compatible. On upgrade SkyView automatically removes the old model files (freeing roughly 1-2 GB of disk), and you must go to Settings / AI Summary and download the new model (about 650 MB). Until that download finishes events get no summaries; detection, recording, notifications and push are entirely unaffected. The old "description detail level" option is gone, and "model precision" is now a single tier so your previous choice reverts to the default. If you generate summaries through a cloud or self-hosted AI service such as Ollama, nothing changes.

**OpenVINO**

- **UPGRADE NOTE -- read this if you use the "local model" for AI summaries** -- the old and new models are not compatible. On upgrade SkyView automatically removes the old model files (freeing roughly 1-2 GB of disk), and you must go to Settings / AI Summary and download the new model (about 650 MB). Until that download finishes events get no summaries; detection, recording, notifications and push are entirely unaffected. The old "description detail level" option is gone, and "model precision" is now a single tier so your previous choice reverts to the default. If you generate summaries through a cloud or self-hosted AI service such as Ollama, nothing changes.
- **Pick which graphics card runs AI summaries** -- summaries can now be pointed at a card by its model name, independently of AI detection. This is mainly about taking load off the host: CPU usage for this part drops to roughly a quarter in our testing. Intel cards are currently marked "experimental" -- try one, and if it cannot run the model it falls back to the CPU automatically.

**CUDA / TRT**

- **UPGRADE NOTE -- read this if you use the "local model" for AI summaries** -- the old and new models are not compatible. On upgrade SkyView automatically removes the old model files (freeing roughly 1-2 GB of disk), and you must go to Settings / AI Summary and download the new model (about 650 MB). Until that download finishes events get no summaries; detection, recording, notifications and push are entirely unaffected. The old "description detail level" option is gone, and "model precision" is now a single tier so your previous choice reverts to the default. If you generate summaries through a cloud or self-hosted AI service such as Ollama, nothing changes. This edition's image also gets about 1.5 GB smaller, since the summary model now ships a single precision tier.
- **Pick which graphics card runs AI summaries** -- summaries can now be pointed at a specific NVIDIA card by its model name, independently of AI detection (detection on one card, summaries on another is a valid setup). This is mainly about taking load off the host: CPU usage for this part drops to roughly a quarter in our testing, with lower memory use too.

### 0.9.31

- **New official Home Assistant integration (HACS)** -- install SkyView's official Home Assistant custom integration in one click via HACS to bring your cameras (live view), AI detection events, person / vehicle / package / doorbell sensors, PTZ control and the recording media library natively into Home Assistant, with no MQTT setup required. A guidance card is on the Automation settings page; it coexists with the existing MQTT option.
- **Object counts in automations + a live count badge** -- automation push / webhook / MQTT / Home Assistant actions gain person_count / vehicle_count / object_count template variables, and the live view now shows a category count badge (people / vehicles / animals / packages) in the top-left.

**OpenVINO**

- **AI inference now runs on Intel Arc discrete GPUs** -- if you have an Intel Arc card (A310 / A380 / A770), you can point inference at it under Settings -> Detection -> Inference backend (previously the discrete card was decode-only and AI inference fell back to the CPU). Integrated-GPU machines are unaffected.

### 0.9.30

- **Choose detection devices by graphics card** — AI detection's "Video decoding" and "AI inference" can now be set directly by graphics-card name (just like Plex); on machines with an integrated GPU plus a discrete card, or multiple cards, assign each independently, while single- or no-GPU machines stay on "Auto".
- **Fixed the device picker snapping back to "Auto" after saving** — choosing a device and saving previously made the dropdown snap back to "Auto" (it was actually saved and in effect); now fixed, so your chosen device shows correctly right after saving.
- **Fixed occasional live view / snapshots not opening in the Home Assistant integration** — if the connection to Home Assistant dropped it previously would not reconnect, leaving live and snapshot links stuck expired; the connection now reconnects automatically, fully resolving this.

### 0.9.29

- **A brand-new "desktop" web console** — the web admin gains a desktop-style interface where live view, playback, the event center, cameras, the face library, automations, the file manager and system settings are independent windows you can drag, resize and minimize, plus freely-placed desktop widgets. The classic console stays available and settings sync across both.
- **Theme and wallpaper follow day and night** — a new "Follow system" theme goes light by day and dark by night, and the desktop wallpaper switches between a matching light / dark pair; you can also upload your own wallpaper and it follows your account across browsers.
- **A smoother event center** — the event list now uses smooth infinite scrolling and loads faster.
- **One-click reset for training data** — wipe all labels and training jobs in one tap, or delete a single job, with leftover artifacts cleaned up automatically.
- **Stay logged in longer** — the login session now lasts 30 days.
- **Fixed history logs you couldn't view or clear** — past logs are compressed and archived; the log center previously couldn't show or clear these, now fixed.
- **Smarter camera adding** — richer device details when adding / discovering cameras (model, MAC, already-added, audio codec), and GB28181 devices grouped by NVR.

### 0.9.28

- **Choose the level of detail for AI summaries** — local AI summaries can now be "Concise" (a single sentence about the subject and what it's doing) or "Detailed" (a full paragraph, the default).
- **Fixed AI summaries failing entirely with self-hosted AI services** — some recent updates to Ollama-style services started rejecting summary requests outright; SkyView now adapts to them automatically and summaries work again.
- **New object list panel in the labeling workbench** — every box in the image is listed on the right where you can re-class, hide or delete it item by item, with two-way hover highlighting between the list and the canvas; press R to skip an entire image.
- **Fixed "continue training" in self-training** — using any previous training result as the base for further training no longer fails, and the "current model" panel no longer shows a job number that matches nothing in the list (update the yunkan-trainer container as well).
- **Detection no longer slows down the longer it runs** — after many hours of continuous running, detection and notifications could lag the live picture by up to about a second; response now stays at its fastest.
- **No more replayed notifications after refreshing the web console** — also fixed the same event occasionally triggering automation rules twice or generating duplicate AI summaries.
- **Local disk usage is now visible when storing to 115 Cloud** — Settings / Storage, System / Storage and the file manager all show a local-disk card (with a breakdown including event snapshots), so you always know where your disk is going.

### 0.9.27 (2026-07-13)

- **Weather recognition (new)** — outdoor cameras can automatically recognize the current weather (sunny / cloudy / haze / rain / snow / thunderstorm); weather changes can drive automations and Home Assistant (for example, remind you to bring in the laundry or close the windows when it starts raining). Off by default; enable it per outdoor camera.
- **Sharper high-accuracy detection tier** — the high-accuracy detection model has been retrained, so people, vehicles, pets and packages are recognized noticeably more accurately, and distant or smaller objects are much less likely to be missed; switch to it on capable hardware (Standard stays the faster default).
- **Scroll-to-zoom in the playback live preview** — the live preview on the web playback page now supports mouse-wheel zoom.

### 0.9.26 (2026-07-10)

- **Urgent: uploads to 115 Cloud were failing completely** — a change on the cloud drive's side stopped earlier versions from uploading any recordings, with no warning at all: recording and playback kept working, footage just quietly stopped reaching the cloud. This release restores uploads and lets SkyView adapt on its own if the cloud drive changes again. If you back up to 115 Cloud, please update as soon as you can.
- **You now get notified when cloud backup stops** — if uploads keep failing for a while, SkyView sends a notification telling you cloud backup has stopped and roughly where to look. Previously a stalled upload had no visible symptom, and users often only found out once the disk filled up and old recordings were cleaned away.
- **New "Cloud backup status" panel** — Settings / 115 Cloud now shows the last successful upload time and how many recordings are still queued; the panel turns into a clear warning if backup has stalled.
- **Push notifications follow each phone's own language** — whatever language you set the app to is the language your notifications arrive in, so several phones in one household can each use their own. The server-side notification language is now only a fallback for older app versions.
- **Fixed an Android crash when switching app language** — after tapping a push notification, changing the app language could crash the app or repeatedly re-open the old event detail (update the mobile app to 0.9.26 as well).

### 0.9.25 (2026-07-09)

- **AI that gets sharper the more you use it** — a new candidate-events and labeling workbench lets you flag false alarms and mislabeled clips, correct them, then fine-tune a detection model that better fits your own scenes in one tap. Training runs on your own NVIDIA GPU machine (installed separately, frees its VRAM when done) or on on-demand cloud compute.
- **Choose a Standard or High-accuracy detection tier** — a new higher-accuracy model makes distant or smaller people / vehicles / objects less likely to be missed; switch to it on capable hardware (ordinary devices keep the faster standard tier).
- **International license-plate recognition** — plate recognition now reads international Latin-character plates (Europe, North America and more), not just Chinese plates; Chinese-plate recognition is unchanged (pick your plate region in the detection settings).
- **New French interface** — mobile, web, push notifications and voice announcements are all available in French.
- **Steadier, self-healing Home Assistant live view** — fixed the HA live-view address occasionally expiring and refusing to open until you restart the container; it now renews ahead of time and keeps self-healing, and the live-access key can be revoked and reissued in one click.
- **Fixed some NVIDIA GPUs not using hardware decoding** — on NVIDIA builds, detection could silently fall back to CPU software decoding with higher load; now fixed to restore GPU hardware decoding automatically.
- **Event list loads more and remembers your place** — no longer capped at 100 events; scroll to load more, and returning from a recording keeps your scroll position (mobile).
- **Leaner and steadier over long runtimes** — addressed slow memory growth in background detection / transcoding for steadier many-camera, always-on setups.
- **Multi-GPU support** — spread cameras across several graphics cards to detect in parallel.
- **Also** — fixed some GB28181 LAN cameras that connect but show no picture; simplified fall-detection settings; more reliable local recording archiving on multi-disk / NAS setups.

### 0.9.23 (2026-06-30)

- **Deep integration with Hikvision / Dahua / Reolink cameras** — the smart events these brands generate on the camera itself (person / vehicle / line-crossing / lens tampering) now flow straight into SkyView, pushing and triggering automations just like SkyView's own AI detection; you also get the camera's built-in white-light illuminator, alarm (light plus siren), continuous PTZ and presets, and two-way audio. Adding one of these cameras now has a "Test connection / probe capabilities" button so you can see what was detected before saving.
- **One-tap white light plus alarm / light automations** — toggle the white-light illuminator from the live view and quick panel (mobile and web); automations can use "turn on the light" and "alarm" actions with an auto-off duration, lighting up and sounding a siren when someone shows up at night.
- **Smarter camera events (on-demand face / plate recognition)** — when one of these cameras reports "person / vehicle", SkyView runs face and license-plate recognition on that frame: a recognized person becomes its own face event (which can push and drive automations), and a recognized plate is added to the matching vehicle event. It runs only at the moment of the event, adding no ongoing load.
- **Faster, clearer images from these cameras** — thumbnails and event snapshots are fetched straight from the camera: quicker, full-resolution, and no more "won't load for ages / comes back blank" on some H.265 cameras; online status is more accurate too.
- **Easier, safer disk cleanup** — cleanup is simplified to two main switches: a total recording-size cap and a whole-disk usage guard. Once the cap is hit, the oldest footage is overwritten automatically like a security NVR; this fully resolves recordings piling up endlessly and filling the disk. If the disk is filled by data outside of SkyView, it never deletes your recordings by mistake — it only warns you.
- **No missed detections when someone enters a dark room and the light kicks in** — fixed the two-to-three seconds, when a light or IR cut switches and the whole frame changes, where the AI could briefly go "blind" and miss the moment.
- **Less local storage used** — for cameras that record only on events, the "no-event" buffer now keeps 5 minutes instead of 1 hour.
- **More reliable two-way audio** — fixed the occasional "fails the first time, works the second" when talking through some Hikvision cameras.
- **Push-language fix** — fixed some Chinese-language users being switched to English notifications after signing in; push language now follows exactly what you pick under Settings, never changed automatically.
- **Also** — more stable over long runtimes (lower memory use in background detection); a better PTZ panel layout on small-screen phones; a new icon for "lens tampering" events on mobile.

### 0.9.22 (2026-06-25)

- **PTZ controls completely redesigned (mobile)** — a clearer four-way direction pad; preset positions become collectible "view chips" picked from a one-tap pop-up; during a live preview you can "go to a preset position" in one tap.
- **Quick voice announcements from the live view / quick panel** — talk through a camera without opening the two-way audio page; choose the announcement voice and reuse frequent phrases from history.
- **Sharper, leaner AI detection** — upgraded detection-region planning so small/distant targets are less likely to be missed; choose per camera whether AI runs on the high-res main stream or the bandwidth-saving sub stream.
- **More flexible ignore zones** — pick how a zone matches a target ("feet step inside" vs. "as soon as they touch/get close", handy for a doorway); fixed an occasional miss when a target walks right along a zone's edge.
- **Fewer tripwire false alerts** — fixed duplicate fake events when a target paces back and forth near a tripwire ("in then out" repeatedly).
- **Jumping from an event into playback lands on the moment** — "view playback" now jumps to when the event happened and focuses just the camera involved.
- **Rarely-streamed cameras no longer shown offline by mistake** — cameras that neither record nor run AI detection now use an independent probe to confirm reachability, and ONVIF cameras fetch thumbnails straight from the camera.
- **Your local disk no longer fills up silently (115 cloud users)** — event snapshots auto-clean on their own retention days/size limit; only event-associated recordings upload, and failed uploads retry automatically.
- **Faster updates, less data** — upgrades download only what actually changed instead of the whole image.

### 0.9.21 (2026-06-23)

- **Mobile playback is now a unified "live + review" experience (Android / iOS)** — opening "Today" shows live, dragging the timeline back seamlessly switches to recent/historical footage; auto-selects the smoothest method, no black screen across segments; mute/volume is remembered.
- **Web playback upgraded to a "monitoring-grade" experience** — live by default plus drag-to-review history on one shared timeline across many channels; seamless transitions across recording segments with virtually no black frames; save custom video-wall layouts that sync with your account.
- **Playback timeline scrolls continuously across days** — no longer cut off at a single day; jumping from an event into playback shows a loading placeholder instead of a blank screen and, on web, lands right at the moment of the event.
- **New "Show camera info" overlay in live monitoring (all clients)** — a switch shows codec, frame rate, bitrate, resolution and protocol in the top-left corner; hidden by default.
- **AI summary on the event detail page (all clients)** — a one-sentence, natural-language summary of "what happened" below the snapshot.
- **Migrate your database to MySQL/MariaDB online (admin)** — SQLite users can migrate to their own MySQL/MariaDB from settings in one click (handy when SQLite gets corrupted on a NAS); first-time setup can also choose MySQL, default stays SQLite. Available on the free tier too.
- **Tripwires can suppress duplicate object alerts** — when enabled, crossing keeps only the "in/out direction" event, with no extra generic detection notification.
- **Fixes** — a false "recording failed" alert right after startup; cameras that can't fetch a new frame now show the last frame, with pull-to-refresh on mobile; full-screen live on Android not responding to taps; the mute button on iOS portrait recordings blocked by a gesture.
- **More fixes** — snapshots/thumbnails not loading on some H.265 cameras; more accurate disk-usage figures in the admin; cleaning recordings now also removes matching events/snapshots (no more orphan events that jump to a blank screen); smoother 115 cloud uploads via better API rate control.

### 0.9.20 (2026-06-17)

- **Smoother live detection boxes (all clients)** — detection boxes in live monitoring are now drawn in real time by the app/web, fixing the stutter and "video never shows up" issues some cameras hit before; boxes track more steadily and no longer flicker in size, with falls marked by a bold red box.
- **Playback upgraded to NVR-style multi-channel sync (web)** — play, scrub and fast-forward several cameras together on one shared timeline; one laggy stream doesn't drag down the others, and the timeline marks which segments have footage vs. gaps.
- **New "File Manager" (admin)** — manage recordings and event snapshots in one place: browse by camera × date, open a full-size image or play a segment, see per-camera disk usage, and physically delete files (clearing both local and 115 cloud, not just records).
- **More reliable recording** — hardened against some cameras silently stopping recording (zero-length clips); it now degrades gracefully to keep capturing video, and a new recording-health monitor flags any camera that should be recording but isn't, right on the dashboard.
- **Birdseye overview now on mobile** — Android/iOS get the Birdseye wall in immersive landscape full-screen with pinch-to-zoom, pan and double-tap reset, auto-selecting the smoothest streaming method.
- **More** — one-tap hide detection boxes on event snapshots (all clients); volume slider + collapsible sidebar in live monitoring (web); settings show factory-recommended values; auto-clean stray recordings (web, off by default).
- **AI master switch now truly stands by to save resources** — turning off AI detection actually releases the GPU/models instead of idling (it previously had no real effect); turning it back on restores in a few seconds.
- **Fixes** — "notify when a zone has been empty for X" firing several times in a row; cameras with detection/recording off wrongly shown offline; an occasional "database busy" error during upgrades; Birdseye freezing after a few seconds and being cropped in landscape; detection boxes not showing on iOS.

### 0.9.19 (2026-06-16)

- **Fixes for 0.9.18** — fixed an error on the Detection Settings → Inference backend page; and the NVIDIA TensorRT acceleration fix mentioned in 0.9.18 (which didn't fully ship) is now applied. Upgrade recommended.

### 0.9.18 (2026-06-16)

- **Works with Apple Home (HomeKit, Pro)** — add cameras to the iPhone/iPad Home app: watch live, use Siri, record motion clips straight to iCloud (HomeKit Secure Video), plus listen to camera audio and talk back from your phone. Pair by scanning a QR code in the admin console; each camera has its own switch.
- **Entry/exit direction is now a single tripwire line** — draw one line instead of two zones; crossing it decides in/out, more accurately and with less setup. Automations can trigger on a specific line. Existing setups migrate automatically.
- **Custom video-wall layouts for live view** — build any layout beyond the built-in grids: drag cameras into cells, resize one to span a bigger block, save multiple layouts and sync them across devices.
- **Smarter automations** — zones/tripwires narrow to the cameras you picked; disabled cameras no longer take part.
- **Choose which object types to detect** — limit detection to the categories you care about (person / bicycle / car / motorcycle / bus / truck / bird / cat / dog), set globally and narrowed per camera; keep just "person + car" and turn off "bird" so passing birds stop flooding you. (Turning off "person" also disables face/pose; turning off "vehicle" disables license plate.)
- **Optical PTZ zoom (mobile)** — zoom-in/zoom-out on the control pad: tap for one step, hold for continuous. True optical zoom, not digital crop.
- **More** — playback calendar marks days that have recordings; live preview remembers your mute choice (mobile); manually pick the hardware AI runs on (CPU / Intel iGPU / NVIDIA GPU / high-speed).
- **NVIDIA high-speed acceleration (TensorRT) usable again** — fixed a bug that made the acceleration page wrongly report "no GPU detected," so even users with a supported GPU couldn't enable it; the GPU is detected correctly now and each model shows "accelerated" the moment it finishes.
- **Performance monitoring covers Intel iGPUs** — the performance page adds Intel integrated-GPU model / utilization / shared memory / clock alongside NVIDIA GPUs, so Intel-platform users (N100 / J4125, etc.) can see iGPU usage; idle detector rows now show the camera name too.
- **New "upgrade cleanup"** — reclaim disk by removing old image versions and historical DB backups in one tap, always keeping the current and rollback versions.
- **Privacy & security** — non-admin users can no longer see camera credentials; secrets in logs/alerts are masked.
- **Localization fixes** — non-Chinese systems default to English; push notifications follow the language selected in the app.
- **Fixes** — better small-target detection (small cats/dogs); certain cameras' recordings possibly filling the disk (with automatic cleanup of leftovers); full-screen ignore zones missing detections at the edge.

### 0.9.17 (2026-06-12)

- **Far fewer false alerts** — a three-layer overhaul: the scene-change (motion) detector was reworked so gradual lighting shifts, lights turning on, IR/night-mode switches and lightning are recognized and skipped, and one-frame blips (a bird flashing by) no longer create events; parked vehicles/objects are no longer re-detected over and over (at most one alert per stay); bursts of same-type events from one camera are collapsed (default one per 60s, adjustable).
- **New Birdseye view** — all cameras stitched server-side into a single overview stream, much lighter than opening every stream.
- **New entry/exit direction detection** — draw two zones at a doorway and events tell "coming in" from "going out"; includes a ready-made "notify when someone comes home" automation template.
- **Home Assistant integration upgrades** — with MQTT connected, each camera also exposes a live-view entity and an event-snapshot image entity (with detection boxes); MQTT/webhook payloads can embed a snapshot link.
- **Enable/disable cameras** — one switch stops streaming/recording/detection and hides the camera's events everywhere; re-enable restores everything.
- **Jump-to-playback lands right before the event** — event timestamps stay accurate under load, and playback now starts 5 seconds before the event.
- **Smaller, faster updates** — semantic AI models are now downloaded on demand instead of being bundled; the image is several GB smaller.
- **Fixes** — occasional corrupted snapshots; idle cameras (no detection/recording) wrongly shown offline; missing audio / periodic stutter on GB28181 cameras; cry-detection-only status not showing; storage usage now reflects the actual recordings folder; mobile apps no longer stretch live/snapshot views for non-16:9 cameras.

**TRT**

- **TensorRT engine now persists** — the one-time GPU-specific engine build is stored under /app/data and survives image updates / container re-creates; the acceleration page in Web Admin (which could show "unavailable") is fixed.

### Template update (2026-06-10)

**CPU / OpenVINO / CUDA**

- **New "SkyView-TRT" variant available** — a TensorRT build for NVIDIA GPUs with the highest inference throughput of the four variants (one-time GPU-specific engine build on first start). Search "SkyView-TRT" in Community Applications.
- **New "Recordings directory" path mapping** — recordings (TB-scale) now have their own entry (container path /app/data/recordings), so you can point them at a big array share / dedicated pool independently of the small appdata state. Existing installs are unaffected: the default points at the current location (.../yunkan/data/recordings), nothing moves. If you change it to a new disk, move the existing recordings there first.

**TRT**

- **New TensorRT (TRT) variant template** — the highest-throughput NVIDIA option. On first start it builds inference engines optimized for your exact GPU (a few minutes, one time; cached in the data directory and reused afterwards). Prefer a no-wait first start? Use "SkyView-CUDA".
- **Separate "Recordings directory" path mapping** — recordings (TB-scale) have their own entry (container path /app/data/recordings), so you can point them at a big array share / dedicated pool independently of the small appdata state.

### 0.9.16 (2026-06-08)

- **Fixed AI detection lagging behind when running many cameras** — with several cameras detecting at once, AI detection could fall tens of seconds behind: events showed up in the Incident Center ~30s late, and "Jump to playback" landed after the event, missing the key moment. Now fixed at the root, so detection is real-time again: events appear almost instantly and "Jump to playback" lands right on the moment. The more cameras, the bigger the improvement.
- **Further fixes for some H.265 (HEVC) cameras** — black screen or missing audio in live view for certain H.265 cameras is fixed.
- **More reliable two-way talk** — fixed occasional connection failures.
- **Web PTZ controls upgraded** — Synology NVR-style pan/tilt/zoom in the web live view (scroll to zoom, hold a direction to pan), plus main/sub stream switching in the device-management live popup.
- **Mobile playback now supports landscape full-screen with pinch-to-zoom / pan; sign-in works with just a public address** (Android / iOS).
- **Update download progress** — the in-app system update now shows a live download progress bar, so you can see how far along the download is instead of staring at a blank screen.
- **Other improvements** — removed an ineffective motion-detection toggle on mobile; eased occasional stalls caused by database contention.

### 0.9.15 (2026-06-07)

- **Fixed "ignore zone" not working for birds and similar targets** — after setting a detection zone to "ignore" and choosing a target (e.g. bird) over the whole frame, birds still kept triggering alerts. Fixed: an ignore zone now suppresses the chosen target types regardless of confidence, so common false alarms like flying birds or swaying branches are cleanly filtered out.
- **Completed missing English / Japanese / Traditional Chinese translations** — detection-zone settings, common dialogs, camera audio capabilities, automation run history, the dashboard AI-detection panel and more previously showed Chinese in non-Chinese UI; now fully translated.
- **Fixed a save error when editing GB/T 28181 cameras** — cameras added via the GB28181 protocol (some NVRs / industrial cameras) could fail to save after editing; fixed.

### 0.9.14 (2026-06-07)

- **Fixed AI detection silently getting stuck on "pending"** — on some cameras AI detection would quietly stop (picture fine, no errors in logs) and only recover after manually toggling detection off/on. Fixed, plus new multi-layer self-healing: a stalled stream now auto-reconnects within ~15s, no manual action.
- **New frozen-frame (camera hang) detection & recovery** — when a camera's picture freezes on a single frame while it still looks online, SkyView now detects it, first auto-reconnects to try to wake the camera, and if it stays frozen marks the camera as faulty and alerts you — instead of silently missing recordings and detections.
- **Fixed AI detection failing to start on some licensed, online machines** — a few machines with a valid license and normal network (panel showing "licensed") couldn't start AI detection; fixed.

### 0.9.13 (2026-06-06)

- **GB/T 28181 cameras and NVRs** — Hikvision / Dahua / Uniview and other devices that support the "GB28181 upstream platform" register automatically once you enter SkyView's connection details; pick channels to import, including multiple NVR channels in one batch. Live view, recording, AI detection, snapshots, PTZ and presets, two-way audio and on-device playback all work like a normal camera.
- **One-tap Home Assistant** — after configuring MQTT, every camera shows up in Home Assistant automatically (online/offline status plus live sensors for person / vehicle / animal / package / face / fall / baby-cry detection), ready to use in your automations. Cameras added or removed sync automatically.
- **Time-lapse recordings** — turn a span of recording into a sped-up clip to review a long period in seconds.
- **Android pull-to-refresh** on the monitor, events and automations screens.
- **Faster, smoother LAN/WAN switching on mobile** — connects to your server faster and more reliably on Wi-Fi at home vs. cellular when away; after a cold start or a network change, pages load automatically without manually switching tabs; the occasional "can't connect even though it works" is fixed.
- Other fixes and polish, including the earlier beta fixes for "no audio" and "AI detection not working" on some H.265 cameras.

### 0.9.12 (2026-06-04)

- **People library** — face recognition is now organized around people: group multiple face samples under one named person for more accurate, stable recognition. The system keeps collecting clearer samples as someone approaches and only alerts on a confirmed stranger (fewer false alarms). Promoted to a top-level menu with naming, merge, split, ignore and hide, synced across web / Android / iOS.
- **Audio now works on more cameras** — cameras using older audio encodings that had no sound in playback, web or live view are transcoded automatically, so playback, live and recordings all have audio.
- **Recording storage management** — set a per-camera max size / retention; over-limit recordings are pruned oldest-first. On 115 cloud storage, cleanup now also deletes the cloud copy. New "missing recordings" reconciliation hides records whose files are gone, with a one-tap scan + cleanup. Storage settings are merged into the recordings page.
- **Smoother web playback** — seamless segment-to-segment playback, ±15-second skip with loading feedback, and a more responsive timeline (cursor-anchored scroll zoom).
- **More accurate offline-camera status** — overview and live views reflect online / offline in near real time; offline cameras show a clean "offline" placeholder instead of a broken image or endless "connecting".
- **Steadier offline notifications** — flickering cameras no longer trigger a flood of online / offline alerts.
- **Service status panel** — a new top-bar user menu and service-status monitor surface each feature's health, errors and warnings.
- **Better iOS live compatibility** — fixed some H.265 (HEVC) cameras showing no picture on iOS; the microphone is no longer held unnecessarily during live / talkback.
- **Smoother notification open** — tapping a push now auto-detects LAN vs. remote before loading details, with loading feedback throughout.
- Other fixes: full-range download failures when exporting 115 recordings by time range; more stable cry / audio detection; clearer activation / migration errors with machine code (four languages).

### 0.9.11 (2026-06-01)

- **Fixed a background error after upgrading** — servers upgraded from an older version could repeatedly log errors in event-recording retention / cleanup because a database column was missing. This now self-heals on upgrade with no manual action.

### 0.9.10 (2026-06-01)

- **Fixed a regression where some pages could fail to load after upgrading** — a small number of users saw blank "Cameras", "Automations", and "Live" pages after updating from the previous version. This now self-heals on upgrade with no manual action.
- **Clearer license plates** — the detection-box outline no longer covers the plate number itself.
- **Improved event list** — thumbnails switched to a landscape aspect ratio, plate / face recognition results now show inline in the list, and unread markers are cleaner.
- Other fixes: iOS "mark all read" not refreshing the list; smoother web playback timeline dragging (cursor-anchored scroll zoom).

### 0.9.9 (2026-06-01)

- **AI scene understanding** — each event gets an automatic natural-language summary ("a person walks up to the door holding a package"), shown on event cards in the web admin and the Android / iOS apps. All inference runs on-box; no OpenAI / Gemini / Claude API key required.
- **Smart event search** — search past events by keyword on web and mobile, with semantic matching (searching "delivery" also surfaces "package" events).
- **Automatic LAN / WAN switching** — configure both a local and a public address for the same server; the app uses whichever is reachable (LAN at home, public when away), plus a one-tap switch on the home screen. The public live-stream host is now editable in Settings and applies instantly.
- **Live detection-box overlay** — overlay recognition boxes and labels (person / vehicle / pet) on the live preview; toggleable on all three clients.
- **Lower-latency live streaming** — added a more compatible playback path with automatic best-method selection for smoother live view across more networks.
- **Redesigned live view, home, and add / edit-camera screens** on mobile, with full per-camera settings (motion sensitivity, per-class detection toggles, PTZ auto-tracking, offline alerts).
- **Cyclist merge** — a person riding a bike / motorcycle is now reported as a single "someone cycling" event instead of separate person + vehicle notifications.
- **Push opens the event detail directly**; event snapshots can be saved to the phone album (with boxes / labels); the web event center adds a zoom / pan snapshot viewer.
- **Per-camera motion-notification cooldown** for cameras without advanced recognition.
- **More accurate license-plate recognition**, especially at distance / under motion blur; plates are merged into the matching vehicle event (one record per car).
- **More reliable Android background keep-alive** to reduce missed push on Chinese OEM phones.
- **AI summary usage panel** to see processing volume, resource use and success rate.
- Stability fixes: camera online / offline false reports, occasionally clipped recording segments, drifting detection boxes, talkback behind a reverse proxy, and a blank "cleanup" log tab; push title / event type / image now stay consistent; fixed duplicate device entries piling up under "bound devices".

### 0.9.8 (2026-05-22)

- More accurate recognition (new in-house model) for people, vehicles, bikes, motorcycles, buses, trucks, birds, cats / dogs, and personal items (backpack / handbag / suitcase).
- Detection / ignore zones can now apply per object type (e.g. an ignore zone that only ignores vehicles still captures passing people).

## SkyView-Trainer

### 0.9.28
- **Fixed "continue training"** — training jobs run by this container now hand back everything needed to reuse their results as the base for further training; previously picking any earlier result failed with an error. Update this container together with the main SkyView container (0.9.28).
- **Fixed image pull failing for this template** — the image is now published under the `:cuda` tag this template references (previously only `:latest` was available).

### 0.9.25 (2026-07-09)
- **Initial release** — SkyView-Trainer is an optional NVIDIA-GPU sidecar for the main SkyView container. It fine-tunes SkyView's on-device object-detection model on your own cameras' footage, entirely on your LAN: in the SkyView admin you confirm or correct the detector's pre-labels (active learning), then start a training job that this container runs on your GPU and hands back an improved model. Training is serial and fully releases GPU memory and RAM when idle, so it can share a GPU with other workloads between jobs.
- **Requirements** — an NVIDIA GPU plus the Unraid "NVIDIA Driver" plugin, and the main SkyView container (any variant) on your LAN. In the main container's Settings / Training page, enter this trainer's URL and the same token you set here. No shared volume needed; datasets and models transfer over HTTP. No NVIDIA GPU? You can fine-tune on on-demand cloud compute from the SkyView admin instead.

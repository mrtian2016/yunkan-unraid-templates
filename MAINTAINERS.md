# Maintaining SkyView for Unraid

The [README](README.md) is the installation and product guide. The five Docker templates live in [templates](templates/). Keep the four server variants and the optional trainer in this repository under one Community Applications (CA) submission.

## Update a release

1. Check the versioned Docker build, image aliases, license checks and WebUI against the features described in the README and each detailed English Overview. Confirm prerequisites for CPU, Intel, NVIDIA and the trainer. Check optional hardware, downloadable models, third-party accounts and cloud services separately.
2. Add full English notes to [CHANGELOG.md](CHANGELOG.md) at the top of the appropriate section. Use a level-three heading such as `### 1.0.1 (2026-12-24)`. Keep previous entries, upgrade warnings and hardware labels. Update **SkyView-Trainer** only when the trainer changes.
3. Run the following commands from the repository root. Replace the example version with the server version being published.

```sh
version=1.0.1
python3 scripts/check-templates.py --sync-changes --server-version "$version"
python3 scripts/check-templates.py --server-version "$version"
git diff --check
git status --short
```

The first command after setting the version writes the complete server history into each server template and the trainer history into its own template. It converts headings, bold text and inline code to plain text and escapes XML characters. The second invocation reads the templates and compares the entire text. For routine checks without a target version, run `python3 scripts/check-templates.py`.

## Review the template diff

- Keep the full English history in each `<Changes>` block. Review the actual wording and dates as well as the generated diff.
- Use plain text in `<Overview>` and configuration descriptions. Keep search terms in one `<ExtraSearchTerms>` element. Use a separate `<Screenshot>` for each image and check the icon, screenshot and support URLs.
- Keep the README's **Local training** heading. The trainer's `<ReadMe>` points to `README.md#local-training`. Check that both README screenshots load outside GitHub as well.
- Place initial values in `Default` and leave `<Config>` elements empty. Keep the trainer token blank, required and masked. For the Intel device, keep `Target` and `Mode` empty and set `Default` to `/dev/dri`.
- Keep the image aliases on `:latest`. Compare ports, mounts and hardware settings with the Unraid Compose file for the same release. Check each WebUI port against its TCP target and each server's `SKYVIEW_SELF_CONTAINER_NAME` against its container name. These templates use host networking and need no separate updater container.

## Publish through Community Applications

For an existing approved repository, push reviewed changes to `main` once the corresponding images are available. CA reads Docker template changes on its next repository refresh. Verify the published revision in a clean checkout and check the listing after refresh.

For the first submission, follow the [builder guide](https://ca.unraid.net/submit/help/builders) and [submission requirements](https://ca.unraid.net/submit/help). Use the [starter repository](https://github.com/unraid/unraid-community-apps-starter) and [XML field reference](https://ca.unraid.net/submit/help/xml-field-reference) for examples.

1. Confirm the repository is public and active. Check the root [MIT license](LICENSE), the non-empty maintainer profile in [ca_profile.xml](ca_profile.xml) and one XML file per template.
2. Sign in to the [CA submission portal](https://ca.unraid.net/submit) with the GitHub account that manages the repository. Enter `https://github.com/mrtian2016/yunkan-unraid-templates`.
3. Run **Validate** and **Scan** against the public revision after meaningful XML changes. Review the parsed listings and resolve any issues. Local checks cover only part of the portal's rules.
4. For a new submission, click **Submit** once the checks pass. Submit the repository once for all templates.

## Support

[GitHub Issues](https://github.com/mrtian2016/yunkan-unraid-templates/issues) is the current support destination. If you open a dedicated thread on the [Unraid forums](https://forums.unraid.net/), add its URL to `<Forum>` in `ca_profile.xml`, update each template's `<Support>` and verify the links before publishing.

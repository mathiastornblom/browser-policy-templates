# Browser policy templates

Ready-made sets of browser policies for administrators, shared by the community. They are used by three free policy generators:

| Generator | Folder here |
| --- | --- |
| [chromium-policy-generator](https://github.com/mathiastornblom/chromium-policy-generator) (Chromium and Google Chrome) | [`chromium/`](chromium/templates) |
| [edge-policy-generator](https://github.com/mathiastornblom/edge-policy-generator) (Microsoft Edge) | [`edge/`](edge/templates) |
| [firefox-policy-generator](https://github.com/mathiastornblom/firefox-policy-generator) (Firefox) | [`firefox/`](firefox/templates) |

Each generator downloads its folder's `index.json` when it starts and shows the templates under **Templates**. Pick one to add its settings to your selection, or to replace your selection with it, then change what you need and download the policy file. The generators also have a built-in copy for when they are offline.

## Templates for Chromium and Google Chrome

| Template | What it does |
| --- | --- |
| [Thin client baseline](chromium/templates/thin-client-baseline.json) | No default-browser prompt, saved passwords, extra profiles, guest mode, background apps or usage reports. |
| [Privacy: send less data](chromium/templates/privacy-less-data.json) | Turns off search suggestions, URL-keyed data collection, spelling service, network prediction and usage reports; blocks third-party cookies. |
| [Security baseline](chromium/templates/security-baseline.json) | Safe Browsing, blocks dangerous downloads and pop-ups, HTTPS upgrades, site isolation, no remote debugging, no extensions. |
| [Kiosk: one web app](chromium/templates/kiosk-single-web-app.json) | One start page; no incognito, guest mode, developer tools, downloads or local files. |
| [Shared PC: nothing left behind](chromium/templates/shared-pc-no-traces.json) | Fresh profile every session, deleted when the browser closes; no saved passwords. |
| [Company start page and bookmarks](chromium/templates/company-start-page.json) | Intranet as start and home page, managed bookmarks folder. |
| [Company search engine](chromium/templates/company-search-engine.json) | Your own search service as the default search engine. |
| [Single sign-on with Kerberos](chromium/templates/single-sign-on-kerberos.json) | Automatic sign-in to intranet sites with Kerberos or NTLM. |
| [Proxy from a PAC file](chromium/templates/proxy-pac-file.json) | Proxy settings from your PAC script, locked for users. |
| [Video meetings](chromium/templates/video-meetings.json) | Camera, microphone and screen sharing for your meeting service without prompts. |
| [Block device access from websites](chromium/templates/block-device-access.json) | No USB, HID, serial, Bluetooth, sensors, location, local files or fonts for websites. |
| [Devices with little memory](chromium/templates/low-memory-devices.json) | Memory Saver on, no background apps. |
| [Google Chrome: no Google sign-in, sync or AI](chromium/templates/chrome-no-google-account-or-ai.json) | Google Chrome only: no browser sign-in, sync, AI Mode or generative AI helpers. |

## Templates for Microsoft Edge

| Template | What it does |
| --- | --- |
| [Thin client baseline](edge/templates/thin-client-baseline.json) | No first-run welcome, default-browser prompt, import, saved passwords, extra profiles, guest mode, feature tips or diagnostic data. |
| [Microsoft Edge: no sign-in, sync, Copilot or extras](edge/templates/no-sign-in-sync-or-extras.json) | No browser sign-in, sync, sidebar, Copilot suggestions, AI writing, themes or model, shopping, Rewards, Drop, Workspaces or news feed. |
| [Privacy: send less data](edge/templates/privacy-less-data.json) | No diagnostic data, personalisation, search suggestions, navigation-error service, network prediction, cloud proofing or feedback; blocks third-party cookies. |
| [Security baseline](edge/templates/security-baseline.json) | Blocks dangerous downloads and pop-ups, HTTPS upgrades, site isolation, look-alike address warnings, no certificate-error click-through, no remote debugging, no extensions. |
| [Kiosk: one web app](edge/templates/kiosk-single-web-app.json) | One start page; no InPrivate, guest mode, developer tools, downloads, favorites editing or local files. |
| [Shared PC: nothing left behind](edge/templates/shared-pc-no-traces.json) | Fresh profile every session, data cleared on exit; no sign-in, sync or saved passwords. |
| [Company start page and favorites](edge/templates/company-start-page.json) | Intranet as start and home page, managed favorites folder. |
| [Company search engine](edge/templates/company-search-engine.json) | Your own search service as the default search engine. |
| [Single sign-on with Kerberos](edge/templates/single-sign-on-kerberos.json) | Automatic sign-in to intranet sites with Kerberos or NTLM. |
| [Proxy from a PAC file](edge/templates/proxy-pac-file.json) | Proxy settings from your PAC script, locked for users. |
| [Video meetings](edge/templates/video-meetings.json) | Camera, microphone and screen sharing for your meeting service without prompts. |
| [Block device access from websites](edge/templates/block-device-access.json) | No USB, HID, serial, Bluetooth, sensors, location, local files, clipboard or fonts for websites. |

Templates with example values (such as `intranet.example.com`) mark them for review; the generators show them as **check value** until you change them.

## Templates for Firefox

| Template | What it does |
| --- | --- |
| [Thin client baseline](firefox/templates/thin-client-baseline.json) | No welcome pages, default-browser prompt, feature tips, import, saved passwords, usage reports or updates from inside Firefox. |
| [Privacy: send less data](firefox/templates/privacy-less-data.json) | No usage reports, studies, search suggestions, Firefox Suggest, prefetching or sponsored content; blocks third-party cookies and trackers. |
| [Security baseline](firefox/templates/security-baseline.json) | HTTPS only, TLS 1.2 or newer, no click-through on security warnings, no pop-ups, extensions or about:config. |
| [Kiosk: one web app](firefox/templates/kiosk-single-web-app.json) | One start page and every other site blocked; no private windows, developer tools or file dialogs. |
| [Shared PC: nothing left behind](firefox/templates/shared-pc-no-traces.json) | Clears all browsing data when Firefox closes; no saved passwords, form data or Mozilla account. |
| [Company start page and bookmarks](firefox/templates/company-start-page.json) | Intranet as start and home page, managed bookmarks folder. |
| [Company search engine](firefox/templates/company-search-engine.json) | Your own search service as the default search engine. |
| [Single sign-on with Kerberos](firefox/templates/single-sign-on-kerberos.json) | Automatic sign-in to intranet sites with Kerberos or NTLM. |
| [Proxy from a PAC file](firefox/templates/proxy-pac-file.json) | Proxy settings from your PAC script, locked for users. |
| [Video meetings](firefox/templates/video-meetings.json) | Camera, microphone, screen sharing and notifications for your meeting service. |
| [Block device access from websites](firefox/templates/block-device-access.json) | No location, serial ports, MIDI, game controllers or VR for websites; local network access must ask. |
| [Devices with little memory](firefox/templates/low-memory-devices.json) | Unloads idle tabs when memory runs low, fewer processes, smaller memory cache. |

Firefox has no recommended level, so these templates set `policies` only. They work in Firefox and Firefox ESR on Linux, Windows and macOS; a version that doesn't know a setting ignores it.

## On UniconOS / eLux

eLux puts its own policy files in the browser's managed folder, next to yours. For Google Chrome (`/setup/google-chrome/managed/`):

| eLux file | When | Sets |
| --- | --- | --- |
| `unicon_default_settings.json` | always | `GSSAPILibraryName`, `AutoOpenFileTypes` (`ica`, `rdp`) |
| `unicon_extension_blocklist.json` | unless the Chrome Enterprise (CEP) feature is installed | `ExtensionInstallBlocklist ["*"]` |
| `unicon_url_blocklist.json` | unless CEP is installed | `URLBlocklist ["file://*"]`, `URLAllowlist` (the Downloads folder) |
| `unicon_startup_settings.json` | each time an eLux application starts Chrome, from its settings in Scout | `ProxySettings`, `AuthServerAllowlist` and `AuthNegotiateDelegateAllowlist` (AllowSSOLists), download folder, `DefaultFileSystemRead/WriteGuardSetting` 2, home page and Home button (Homepage), `PromotionsEnabled` false |
| `unicon_prompt_suppression.json` | when SuppressPrompts is on | `PasswordManagerEnabled`, `AutofillAddressEnabled`, `AutofillCreditCardEnabled` false, Citrix `AutoLaunchProtocolsFromOrigins` |
| `google_chrome_memory_saver.json` | when the memory saver feature is installed | `HighEfficiencyModeEnabled`, `MemorySaverModeSavings` 2, `TotalMemoryLimitMb` |

Chrome reads every file in the folder in name order, and when two files set the same policy, **the file whose name sorts last wins**. Chrome doesn't merge lists across files. A file with the generator's default name (`chrome-policies.json`) sorts before eLux's files, so eLux's values are used for these keys. That keeps eLux's protections in place; set those values in Scout instead. Name your file so it sorts later (for example `zz-chrome-policies.json`) only when you mean to replace eLux's value.

Templates that touch one of these keys say what happens on eLux in their notes, and the Chromium and Edge generators mark these settings with an **eLux** tag and tell you which value wins.

### Microsoft Edge on eLux

For Microsoft Edge, eLux uses `/setup/microsoft-edge/managed/`. Two of its files are links to files that the Edge launcher writes in `/tmp/microsoft-edge/` each time Edge starts:

| eLux file | When | Sets |
| --- | --- | --- |
| `unicon_default_settings.json` | always | `ExtensionInstallBlocklist ["*"]`, `ExtensionManifestV2Availability` 2, `AutoOpenFileTypes` (`ica`, `rdp`), and `GSSAPILibraryName`, which Microsoft's policy list doesn't have |
| `unicon_startup_settings.json` | each time an eLux application starts Edge, from its settings in Scout | `ProxyMode`, `ProxyServer` or `ProxyPacUrl`, `ProxyBypassList`, `AuthServerAllowlist` (usually empty), download folder, `PromotionalTabsEnabled` false, and `URLBlacklist ["file://*"]`, an old name that Microsoft's policy list no longer has |
| `unicon_prompt_suppression.json` | each time Edge starts, when SuppressPrompts is on | `PasswordManagerEnabled`, `AutofillAddressEnabled`, `AutofillCreditCardEnabled` false, Citrix `AutoLaunchProtocolsFromOrigins` |

The same rule applies: the file whose name sorts last wins, and the Edge generator's default name (`edge-policies.json`) sorts before eLux's files. `ProxySettings` in any file replaces eLux's older proxy policies, whatever the name. The Edge generator marks these settings with an **eLux** tag too.

### Firefox on eLux

Firefox works differently. Each time it starts, eLux builds one policy file from three parts, in this order:

| Part | Sets |
| --- | --- |
| `/usr/share/firefox/policies/unicon.json`, always | `BlockAboutAddons`, `BlockAboutConfig`, `BlockAboutProfiles`, `BlockAboutSupport`, `DisableSetDesktopBackground`, `DisableMasterPasswordCreation`, `DisableAppUpdate`, `DisableDeveloperTools`, `DisableFeedbackCommands`, `DisableFirefoxScreenshots`, `DisableFirefoxAccounts`, `DisableFirefoxStudies`, `DisableForgetButton`, `DisableFormHistory`, `DisablePocket`, `DisablePrivateBrowsing`, `DisableProfileImport`, `DisableProfileRefresh`, `DisableSafeMode`, `DisableSecurityBypass` `{"InvalidCertificate": false, "SafeBrowsing": false}`, `DisableSystemAddonUpdate`, `DisableTelemetry`, `DisplayBookmarksToolbar` `false`, `DisplayMenuBar` `false`, `DontCheckDefaultBrowser`, `EnableTrackingProtection` `{"Value": false, "Locked": false}`, `NoDefaultBookmarks`, `OfferToSaveLogins` `false`, `OverrideFirstRunPage` `""`, `InstallAddonsPermission` `{"Default": false}`, and `Handlers` for `ica` and `rdp` files. Names without a value are `true`. |
| Scout and the device, when configured | `Proxy`, `Homepage`, `RequestedLocales` (always, the desktop language), `Certificates`, `SecurityDevices`, `Authentication` (proxy credential passthrough), `Handlers` and `AutoLaunchProtocolsFromOrigins` for Citrix links (SuppressPrompts) |
| Your files in `/setup/firefox/policies/`, in name order | anything |

So **your file always wins over eLux, whatever its name**. A policy in your file replaces eLux's as a whole; only `Handlers` and `Preferences` are merged entry by entry. Firefox templates that replace one of eLux's values say so in their notes, and the Firefox generator lists them in its summary.

## Share a template

There are three ways, from easiest to most independent. [CONTRIBUTING.md](CONTRIBUTING.md) has every step.

1. **Suggest it in an issue.** No Git needed: [open a "New template" issue](../../issues/new?template=new-template.yml) and attach the file the generator saved for you. A maintainer adds it.
2. **Add it here with a pull request**, right in the GitHub website. Your template then ships with the community set and in the generators' built-in copy.
3. **Keep your own template repository.** Create a repository from this one with **Use this template**, put your templates in it, and add it in the generator under *Templates → Template sources*. You decide what goes in and when. Ask for it to be listed in [`sources.json`](sources.json), and every generator shows your templates to everyone.

## Layout

```
<browser>/templates/<id>.json   one template per file; edit these
<browser>/index.json            every template of the folder in one file; built by CI, don't edit
sources.json                    other people's template repositories that the generators also read
schema/template.schema.json     JSON Schema for a template file
tools/build_index.py            checks the templates and rebuilds the index files
```

## A template file

```json
{
  "id": "kiosk-single-web-app",
  "name": "Kiosk: one web app",
  "description": "Opens one web address at start and keeps users from wandering off.",
  "tags": ["kiosk", "thin client"],
  "author": "your-github-name",
  "review": ["HomepageLocation"],
  "policies": {
    "HomepageLocation": "https://intranet.example.com/",
    "IncognitoModeAvailability": 1
  },
  "recommended": {
    "ShowHomeButton": true
  }
}
```

| Field | | Meaning |
| --- | --- | --- |
| `id` | required | Lower-case words joined by dashes, the same as the file name. |
| `name` | required | Short title, at most 80 characters. |
| `description` | required | What it does and who it is for, in plain words. |
| `policies` | required* | Mandatory settings: policy name and value, exactly as in the policy file. |
| `recommended` | required* | Recommended settings (Chromium, Chrome and Edge). Firefox has no recommended level. |
| `tags` | | Words to search on. |
| `author` | | Your GitHub user name. |
| `browsers` | | In `chromium/`: `["chromium"]`, `["chrome"]` or both (the default). Use `["chrome"]` for templates with policies that only work in Google Chrome. |
| `minVersion` | | Lowest browser major version the template is meant for. |
| `review` | | Settings people must change before use, such as example addresses. The generators point them out. |
| `notes` | | Anything else to know. |

\* At least one of `policies` and `recommended`.

The generators check every value against the official policy list when a template is loaded, and skip settings that don't exist or have the wrong type, so a template can't break a policy file.

## License

MIT. By contributing a template you agree to publish it under the same license. This project is not affiliated with or endorsed by Google, Microsoft or Mozilla.

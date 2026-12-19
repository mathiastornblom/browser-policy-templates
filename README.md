# Browser policy templates

Ready-made, community-maintained policy sets for the policy generators:

- [chromium-policy-generator](https://github.com/mathiastornblom/chromium-policy-generator) (Chromium and Google Chrome): [`chromium/`](chromium/templates)
- [edge-policy-generator](https://github.com/mathiastornblom/edge-policy-generator) (Microsoft Edge): [`edge/`](edge/templates)
- [firefox-policy-generator](https://github.com/mathiastornblom/firefox-policy-generator) (Firefox): [`firefox/`](firefox/templates)

Each generator downloads its folder's `index.json` when it starts and lists the templates under **Templates**. Pick one to add its settings to your selection, or to replace your selection with it, and then change what you need before you download the policy file. Each generator also has a built-in copy of the templates for when it is offline.

## Layout

```
<browser>/templates/<id>.json   one template per file; edit these
<browser>/index.json            every template of the folder in one file; built by CI, do not edit
schema/template.schema.json     JSON Schema for a template file
tools/build_index.py            checks the templates and rebuilds the index files
```

## A template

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

The generators check every value against the official policy templates when you load a template, and skip settings that don't exist or have the wrong type, so a template can't break a policy file.

See [CONTRIBUTING.md](CONTRIBUTING.md) to add or improve a template.

## License

MIT. By contributing a template you agree to publish it under the same license.

#!/usr/bin/env python3
"""Check the templates and build <browser>/index.json from <browser>/templates/*.json.

  python3 tools/build_index.py          rebuild every index.json
  python3 tools/build_index.py --check  fail if a template is invalid or an index is out of date

Uses only the Python standard library.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BROWSERS = {
    # folder: values allowed in a template's "browsers" list
    "chromium": {"chromium", "chrome"},
    "edge": {"edge"},
    "firefox": {"firefox"},
}
FIELDS = {"id", "name", "description", "tags", "author", "browsers", "minVersion", "review", "policies", "recommended", "notes"}
# Policies that eLux (UniconOS) sets itself in the browser's managed folder, per
# folder here, and the value it sets (None: depends on Scout settings). A template
# that sets one of them to another value must say in its notes what happens on eLux.
# Keep in step with web/elux.json in chromium-policy-generator and edge-policy-generator.
ELUX = {
    "chromium": {
        "AuthNegotiateDelegateAllowlist": None, "AuthServerAllowlist": None,
        "AutoLaunchProtocolsFromOrigins": None, "AutoOpenFileTypes": ["ica", "rdp"],
        "AutofillAddressEnabled": False, "AutofillCreditCardEnabled": False,
        "DefaultDownloadDirectory": "/home/elux/Downloads", "DownloadDirectory": "/home/elux/Downloads",
        "DefaultFileSystemReadGuardSetting": 2, "DefaultFileSystemWriteGuardSetting": 2,
        "ExtensionInstallBlocklist": None,  # ["*"], but removed with CEP
        "GSSAPILibraryName": None,
        "HighEfficiencyModeEnabled": True, "MemorySaverModeSavings": 2, "TotalMemoryLimitMb": None,
        "HomepageIsNewTabPage": False, "HomepageLocation": None, "ShowHomeButton": True,
        "PasswordManagerEnabled": False, "PromotionsEnabled": False, "ProxySettings": None,
        "URLAllowlist": None, "URLBlocklist": ["file://*"],
    },
    # /setup/microsoft-edge/managed/: unicon_default_settings.json, unicon_startup_settings.json
    # and unicon_prompt_suppression.json. ProxySettings is not set by eLux, but it replaces the
    # older proxy policies that eLux does set, so a template with it must explain that too.
    "edge": {
        "AuthServerAllowlist": None, "AutoLaunchProtocolsFromOrigins": None,
        "AutoOpenFileTypes": ["ica", "rdp"], "AutofillAddressEnabled": False, "AutofillCreditCardEnabled": False,
        "DefaultDownloadDirectory": "/home/elux/Downloads", "DownloadDirectory": "/home/elux/Downloads",
        "ExtensionInstallBlocklist": ["*"], "ExtensionManifestV2Availability": 2,
        "PasswordManagerEnabled": False, "PromotionalTabsEnabled": False,
        "ProxyBypassList": None, "ProxyMode": None, "ProxyPacUrl": None, "ProxyServer": None, "ProxySettings": None,
    },
}
ID = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
NAME = re.compile(r"^[A-Za-z0-9_.-]+$")


def check(path, folder):
    errors = []
    try:
        t = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return None, [f"not valid JSON: {e}"]
    if not isinstance(t, dict):
        return None, ["must be a JSON object"]
    for k in sorted(set(t) - FIELDS):
        errors.append(f"unknown field {k!r}")
    if t.get("id") != path.stem:
        errors.append(f"id must match the file name ({path.stem!r})")
    if not isinstance(t.get("id"), str) or not ID.match(t.get("id", "")):
        errors.append("id: lower-case letters, digits and dashes only")
    for k in ("name", "description"):
        if not isinstance(t.get(k), str) or not t[k].strip():
            errors.append(f"{k} is required text")
    if len(t.get("name", "")) > 80:
        errors.append("name: at most 80 characters")
    for k in ("tags", "review", "browsers"):
        if k in t and not (isinstance(t[k], list) and all(isinstance(x, str) for x in t[k])):
            errors.append(f"{k} must be a list of strings")
    if "browsers" in t and isinstance(t["browsers"], list):
        bad = set(t["browsers"]) - BROWSERS[folder]
        if bad or not t["browsers"]:
            errors.append(f"browsers: use {sorted(BROWSERS[folder])}")
    if "minVersion" in t and not (isinstance(t["minVersion"], int) and t["minVersion"] > 0):
        errors.append("minVersion must be a positive whole number")
    for k in ("author", "notes"):
        if k in t and not isinstance(t[k], str):
            errors.append(f"{k} must be text")
    names = set()
    for k in ("policies", "recommended"):
        if k not in t:
            continue
        if not isinstance(t[k], dict):
            errors.append(f"{k} must be a JSON object of policy names and values")
            continue
        for n in t[k]:
            if not NAME.match(n):
                errors.append(f"{k}: {n!r} is not a policy name")
            if n in names:
                errors.append(f"{n} is in both policies and recommended")
            names.add(n)
    if not names:
        errors.append("set at least one policy in policies or recommended")
    if folder in ELUX:
        elux = ELUX[folder]
        sets = {**t.get("policies", {}), **t.get("recommended", {})} if all(isinstance(t.get(k, {}), dict) for k in ("policies", "recommended")) else {}
        clash = sorted(n for n, v in sets.items() if n in elux and (elux[n] is None or elux[n] != v))
        if clash and "eLux" not in t.get("notes", ""):
            errors.append(f"eLux sets {', '.join(clash)} itself; say in notes what happens on eLux (see CONTRIBUTING.md)")
    for n in t.get("review", []) if isinstance(t.get("review"), list) else []:
        if n not in names:
            errors.append(f"review: {n} is not set in this template")
    if folder == "firefox":
        errors += check_elux_firefox(t)
    return t, errors


def build(folder):
    found, problems = [], []
    for path in sorted((ROOT / folder / "templates").glob("*.json")):
        t, errors = check(path, folder)
        problems += [f"{folder}/templates/{path.name}: {e}" for e in errors]
        if t is not None and not errors:
            found.append(t)
    found.sort(key=lambda t: t["name"].lower())
    index = {"schema": 1, "browser": folder, "templates": found}
    return json.dumps(index, indent=2, ensure_ascii=False) + "\n", problems


# The same for Firefox: eLux's defaults (unicon.json) and what it adds when Firefox
# starts. The user's file always wins there. Handlers and Preferences are left out,
# because eLux merges them entry by entry.
# Keep in step with web/elux.json in firefox-policy-generator.
ELUX_FIREFOX = {
    "BlockAboutAddons": True,
    "BlockAboutConfig": True,
    "BlockAboutProfiles": True,
    "BlockAboutSupport": True,
    "DisableSetDesktopBackground": True,
    "DisableMasterPasswordCreation": True,
    "DisableAppUpdate": True,
    "DisableDeveloperTools": True,
    "DisableFeedbackCommands": True,
    "DisableFirefoxScreenshots": True,
    "DisableFirefoxAccounts": True,
    "DisableFirefoxStudies": True,
    "DisableForgetButton": True,
    "DisableFormHistory": True,
    "DisablePocket": True,
    "DisablePrivateBrowsing": True,
    "DisableProfileImport": True,
    "DisableProfileRefresh": True,
    "DisableSafeMode": True,
    "DisableSecurityBypass": {"InvalidCertificate": False, "SafeBrowsing": False},
    "DisableSystemAddonUpdate": True,
    "DisableTelemetry": True,
    "DisplayBookmarksToolbar": False,
    "DisplayMenuBar": False,
    "DontCheckDefaultBrowser": True,
    "EnableTrackingProtection": {"Value": False, "Locked": False},
    "NoDefaultBookmarks": True,
    "OfferToSaveLogins": False,
    "OverrideFirstRunPage": "",
    "InstallAddonsPermission": {"Default": False},
    # From Scout or the device, when Firefox starts.
    "Proxy": None,
    "Homepage": None,
    "SecurityDevices": None,
    "RequestedLocales": None,
    "Certificates": None,
    "Authentication": None,
    "AutoLaunchProtocolsFromOrigins": None,
}


def check_elux_firefox(t):
    policies = t.get("policies", {})
    if not isinstance(policies, dict):
        return []
    clash = sorted(n for n, v in policies.items() if n in ELUX_FIREFOX and (ELUX_FIREFOX[n] is None or ELUX_FIREFOX[n] != v))
    if clash and "eLux" not in str(t.get("notes", "")):
        return [f"eLux sets {', '.join(clash)} itself; say in notes what this replaces on eLux (see CONTRIBUTING.md)"]
    return []


REPO = re.compile(r"^(https://github\.com/)?[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9._-]{1,100}$")


def check_sources():
    """sources.json lists other template repositories; only the community repository has one."""
    path = ROOT / "sources.json"
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        return [f"sources.json: not valid JSON: {e}"]
    if not isinstance(data, dict) or data.get("schema") != 1 or not isinstance(data.get("sources"), list):
        return ['sources.json: must be {"schema": 1, "sources": [...]}']
    errors, ids = [], set()
    for i, s in enumerate(data["sources"]):
        where = f"sources.json: entry {i + 1}"
        if not isinstance(s, dict):
            errors.append(f"{where}: must be an object")
            continue
        for k in sorted(set(s) - {"id", "name", "repo", "branch", "description", "browsers"}):
            errors.append(f"{where}: unknown field {k!r}")
        if not isinstance(s.get("id"), str) or not ID.match(s.get("id", "")):
            errors.append(f"{where}: id: lower-case letters, digits and dashes only")
        elif s["id"] in ids:
            errors.append(f"{where}: id {s['id']!r} is used twice")
        else:
            ids.add(s["id"])
        if not isinstance(s.get("name"), str) or not s["name"].strip():
            errors.append(f"{where}: name is required text")
        if not isinstance(s.get("repo"), str) or not REPO.match(s.get("repo", "").rstrip("/")):
            errors.append(f"{where}: repo must be a GitHub repository, like https://github.com/owner/name")
    return errors


def main():
    check_only = "--check" in sys.argv[1:]
    failed = False
    for p in check_sources():
        print("error:", p)
        failed = True
    for folder in BROWSERS:
        text, problems = build(folder)
        for p in problems:
            print("error:", p)
        failed |= bool(problems)
        out = ROOT / folder / "index.json"
        current = out.read_text(encoding="utf-8") if out.exists() else ""
        if check_only:
            if current != text:
                print(f"error: {folder}/index.json is out of date; run python3 tools/build_index.py")
                failed = True
        elif not problems and current != text:
            out.write_text(text, encoding="utf-8")
            print(f"wrote {folder}/index.json")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

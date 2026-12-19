# Contributing a template

Good templates solve one clear need (a kiosk, a shared PC, a privacy baseline), use only current, non-deprecated policies, and explain in the description what they change.

1. **Build it in the generator.** Select the settings in the generator, open **Templates**, and use **Save selection as template**. It downloads a template file in the right format.
2. **Fork this repository** and put the file in the browser's `templates/` folder, for example `chromium/templates/kiosk-single-web-app.json`. The file name must be the template's `id` plus `.json`.
3. **Check it** (optional, CI does it too):

   ```bash
   python3 tools/build_index.py
   ```

4. **Open a pull request.** Say what the template is for and which browser versions you tested it with. CI checks the file; the index is rebuilt automatically after the merge.

## Rules

- No secrets, real internal host names, licence keys or enrolment tokens. Use `example.com` addresses and list those settings in `review`.
- Use the policy names and value types of the official templates for that browser.
- Keep a template focused. Two small templates that people can combine are better than one large one.
- In `chromium/`, set `"browsers": ["chrome"]` when a template uses policies that only work in Google Chrome (Google account, sync, Gemini and other AI features, Chrome Remote Desktop, cloud management).
- Write the description in plain words for an administrator who has not read the policy documentation.

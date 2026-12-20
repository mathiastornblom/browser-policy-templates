# Contributing templates

Thank you for sharing! A good template solves one clear need (a kiosk, a shared PC, a privacy baseline), uses only current, non-deprecated policies, and says in plain words what it changes.

## Step 1: make the template file in the generator

1. Start the generator for your browser ([Chromium/Chrome](https://github.com/mathiastornblom/chromium-policy-generator/releases/latest), [Edge](https://github.com/mathiastornblom/edge-policy-generator/releases/latest), [Firefox](https://github.com/mathiastornblom/firefox-policy-generator/releases/latest)).
2. Select the settings the template should set, and give each the value you want. Use `example.com` addresses for anything that depends on the organization.
3. Click **Templates** at the top right, and open **Save your selection as a template** at the bottom of the panel.
4. Fill in a short **name**, a **description** of what it does and who it is for, and a few **tags**. Click **Download template**. You get a file such as `kiosk-for-the-reception.json`.
5. Open the file in a text editor and check it:
   - add `"author": "your-github-name"`;
   - list example values that people must change in `"review"`, for example `"review": ["HomepageLocation"]`;
   - remove anything that is specific to your organization: host names, licence keys, enrolment tokens, passwords.

Then share it in one of the three ways below.

## Way A: suggest it in an issue (no Git needed)

1. Open [a new "New template" issue](../../issues/new?template=new-template.yml).
2. Fill in the form, and drag the template file into the *Template file* box (or paste its contents).
3. Submit. A maintainer checks it and adds it, and you are named as the author.

## Way B: add it with a pull request (in the browser)

1. Sign in to GitHub and open the browser's templates folder in this repository, for example [`chromium/templates`](chromium/templates).
2. Click **Add file → Upload files**, and drop your template file there. The file name must be the template's `id` plus `.json`, for example `kiosk-for-the-reception.json`.
3. Under *Commit changes*, choose **Create a new branch for this commit and start a pull request**, and click **Propose changes**.
4. In the pull request, say what the template is for and which browser version you tested it with. Click **Create pull request**.
5. The *Templates* check runs and tells you if anything in the file needs fixing. Fix it by opening the file in your branch and clicking the pencil icon.
6. After a maintainer merges it, the index is rebuilt automatically, and the generators show your template the next time they start.

If you prefer the command line: fork, add the file, run `python3 tools/build_index.py` to check it, commit, push and open a pull request.

## Way C: keep your own template repository

Use this when your team wants its own templates, maintained on its own schedule, or templates that are too specific for the community set.

1. On this repository's page, click **Use this template → Create a new repository**. Give it a name, for example `browser-policy-templates`, and make it **public** (the generators read it without signing in).
2. In your new repository, delete the example templates you don't want from `chromium/templates/`, `edge/templates/` and `firefox/templates/`, and delete `sources.json`.
3. Add your template files to the browser folders, as in Way B (*Add file → Upload files*). You can commit straight to `main`.
4. Check the **Actions** tab: after each change, the *Templates* workflow checks your templates and commits the rebuilt `index.json` files. If it fails with a permission error when it pushes, go to **Settings → Actions → General → Workflow permissions**, choose **Read and write permissions**, save, and run the workflow again.
5. In the generator, click **Templates**, open **Template sources**, type `your-name/browser-policy-templates` (or paste the repository link) and click **Add source**. Your templates appear with *from your-name/…* on them. Everyone who adds your repository sees them the same way.
6. **Get listed (optional).** To have every generator show your templates without adding the source, open a pull request here that adds your repository to [`sources.json`](sources.json):

   ```json
   {
     "schema": 1,
     "sources": [
       {
         "id": "your-name",
         "name": "Your team's templates",
         "repo": "https://github.com/your-name/browser-policy-templates",
         "description": "Templates for schools in our region"
       }
     ]
   }
   ```

   Add `"branch": "stable"` if the templates are not on the default branch. A listed repository should follow the same rules as this one; a maintainer may unlist it if it doesn't.

## Rules for every template

- No secrets, real internal host names, licence keys or enrolment tokens. Use `example.com` addresses and list those settings in `review`.
- Use the policy names and value types of the official policy list for that browser, and settings that work on Linux, since many users deploy to Linux thin clients.
- Keep a template focused. Two small templates that people can combine are better than one large one.
- In `chromium/`, set `"browsers": ["chrome"]` when a template uses policies that only work in Google Chrome (Google account, sync, Gemini and other AI features, Chrome Remote Desktop, cloud management).
- In `chromium/` and `edge/`, check the keys eLux sets itself ([On UniconOS / eLux](README.md#on-uniconos--elux)). If your template sets one of them to another value, say in `notes` what happens on eLux, starting with "On eLux:". The check fails otherwise.
- In `edge/`, avoid policies that only work with a Microsoft Entra ID sign-in or cloud management, unless the template is about that.
- Write the description in plain words for an administrator who has not read the policy documentation.
- No logos, trademarks or branding of browser vendors or other companies.
- In `firefox/`, the user's file always wins over eLux ([Firefox on eLux](README.md#firefox-on-elux)). If your template sets a policy that eLux also sets to another value, say in `notes` what it replaces, starting with "On eLux:". The check fails otherwise.

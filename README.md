# Abdessamed Zaaraoui — academic website

## See the site on your computer
1. Open Terminal in this `website` folder.
2. Run: `python3 -m http.server 8000`
3. Open http://localhost:8000
(You can also double-click `index.html`; everything shows, but edits from the admin panel appear only through the server.)

## Admin panel: edit everything, change and add photos, write posts
1. Install Node.js once (nodejs.org).
2. Keep the first Terminal running, open a second one in this folder and run: `npx decap-server`
3. Open http://localhost:8000/admin/ and click "Login".

In the admin panel you can:
- write **News posts** with a picture, text and a link;
- add, replace or remove **gallery photos and videos** (with captions and links);
- change the **portrait**, biography, profile links (Google Scholar, LinkedIn, ORCID, ResearchGate) and name scripts;
- edit the **thesis** text and the six exponence types;
- add **publications** (with DOI link, PDF, picture), **talks** and **posters** (with photo and slides/PDF),
  **teaching**, **events** (with picture) and **collaborations**.
Uploaded files go to `assets/img/uploads/`. Changes are saved into `data/*.json` and show on the site immediately.

## Putting it online (free)
GitHub Pages: create a repository, upload this folder, enable Pages (Settings → Pages → main branch).
Then put `your-username/your-repo` in `admin/config.yml` (the `repo:` line) to use the admin panel online.
Online login needs a small free GitHub OAuth helper; I will set this up with you when we publish.

## Visitor statistics and messages
- GoatCounter (free, no cookies): sign up, then un-comment the last script line in `src/template.html` with your code.
- Contact form: create a free Formspree form and replace `YOUR_FORM_ID` in `src/template.html`.
After changing `src/template.html`, run `python3 build.py` to regenerate `index.html`.

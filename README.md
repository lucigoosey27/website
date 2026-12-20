# rubbishgames.com.au

The Rubbish Games studio website: plain HTML and CSS, hosted on GitHub Pages. No build step, no frameworks, no npm, no cookies, no trackers.

```
index.html               Home
games/                   The studio's games, one card each (add a card for a new game)
tiny-conquerors/         The Tiny Conquerors page
about/                   About the studio
press/                   Press kits: facts and descriptions, no downloads
contact/                 Contact and support
privacy/                 Privacy policy (draft: the studio to review)
terms/                   Terms of use (draft: the studio to review)
404.html                 "Page not found" (GitHub Pages serves it automatically)
assets/css/studio.css    The studio's styles (every page except tiny-conquerors/)
assets/css/site.css      The Tiny Conquerors page's own styles
assets/fonts/            Darumadrop One, Silkscreen and Jost (studio), Fredoka (Tiny Conquerors), each with its licence
assets/img/              Optimised images (AVIF, WebP and JPEG/PNG)
assets/img/studio/       The studio logos, tab icons and share card
assets/video/            The short looping gameplay clips (no sound)
CNAME                    The custom domain: rubbishgames.com.au
.nojekyll                Tells GitHub Pages to serve the files as they are
tools/                   One-off scripts that made the images and video (not needed to run the site)
PLAN.md, CHANGELOG.md    Internal notes: kept on this PC only, never pushed (in .gitignore)
```

## Preview on your own computer

The pages use links that start with `/`, so open them through a tiny local server, not by double-clicking the file. In PowerShell, in this folder:

```powershell
python -m http.server 8000
```

Then open http://localhost:8000 in a browser. Press Ctrl+C in PowerShell to stop it.

## Put it online: Luci's steps

Nothing below has been done. Each step is yours. Labels are from GitHub's docs (read on 6 Dec 2026); GitHub sometimes renames things.

### 1. Create the repository

1. Sign in to GitHub. Top right, **+**, then **New repository**.
2. Name it, for example `rubbishgames-website`. Choose **Public**: on a free GitHub account, Pages only works for public repositories. Anyone can read a public repository's files and history, so the internal notes (`PLAN.md`, `CHANGELOG.md`) stay out of it (see `.gitignore`).
3. Don't add a README, .gitignore or licence (this folder already has a README). Click **Create repository**.

### 2. Push this folder

GitHub Desktop is installed on this PC, so the easiest way is:

1. GitHub Desktop: **File**, then **Add local repository**, then choose this website folder. It will offer to **create a repository** here: accept.
2. Write a summary such as "First version of the website" and click **Commit to main**.
3. Click **Publish repository**. Untick "Keep this code private" if you want it public, pick the account, and publish. (If you made the empty repository in step 1 first, GitHub Desktop may instead ask you to pick it as the remote (verify); either way works.)

Or, with git on the command line, in this folder:

```powershell
git init -b main
```

```powershell
git add .
```

```powershell
git commit -m "First version of the website"
```

```powershell
git remote add origin https://github.com/YOUR-USERNAME/rubbishgames-website.git
```

```powershell
git push -u origin main
```

### 3. Turn on GitHub Pages

1. In the repository: **Settings**, then **Pages** (in the sidebar under "Code, planning, and automation").
2. Under **Build and deployment**, **Source**: choose **Deploy from a branch**.
3. Branch: **main**, folder: **/ (root)**. Click **Save**.
4. After a minute or two the page shows the site's address, something like `https://YOUR-USERNAME.github.io/rubbishgames-website/`. (At that address the styles may look broken, because the site expects to live at the root of a domain. It looks right once the custom domain works.)

### 4. Verify the domain (recommended)

This stops anyone else claiming rubbishgames.com.au on GitHub. It's done in your **account** settings, not the repository's.

1. Profile picture (top right), **Settings**, then **Pages**.
2. **Add a domain**, type `rubbishgames.com.au`, then **Add domain**.
3. GitHub shows a **TXT record** to add. Its name looks like `_github-pages-challenge-YOUR-USERNAME` and it has a value to copy. Add it at the registrar (step 5).
4. Once the record is in (it can take up to 24 hours), go back, click the **...** menu next to the domain, **Continue verifying**, then **Verify**. Keep the TXT record afterwards.

### 5. Add the DNS records at the domain registrar

Sign in where you bought rubbishgames.com.au and open its DNS settings. Delete any old "parked" or placeholder records for the bare domain (`@`) and for `www` first. Then add:

| Type | Name (host) | Value |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| AAAA | @ | 2606:50c0:8000::153 |
| AAAA | @ | 2606:50c0:8001::153 |
| AAAA | @ | 2606:50c0:8002::153 |
| AAAA | @ | 2606:50c0:8003::153 |
| CNAME | www | YOUR-USERNAME.github.io |
| TXT | _github-pages-challenge-YOUR-USERNAME | (the value from step 4) |

- The IP addresses are from GitHub's "Managing a custom domain" page.
- The `www` CNAME points to your GitHub username followed by `.github.io`, **without** the repository name.
- Some registrars want the name written as the full domain (`rubbishgames.com.au`) instead of `@`, or `www.rubbishgames.com.au` instead of `www`. (verify at your registrar)
- Don't add wildcard records (`*.rubbishgames.com.au`); GitHub warns against them.
- DNS changes can take from minutes to a day or two to spread. (verify)

### 6. Set the custom domain

1. Back in the repository: **Settings**, then **Pages**.
2. Under **Custom domain**, type `rubbishgames.com.au` and click **Save**. (This repository already has the `CNAME` file GitHub would make, so it may say nothing has changed: that's fine.)
3. GitHub runs a DNS check. If it fails, wait for the DNS records to spread and try again.

### 7. Tick Enforce HTTPS

1. Same page: tick **Enforce HTTPS**.
2. GitHub says this option can take **up to 24 hours** to appear while it gets a certificate. If it stays stuck, click **Remove** next to the custom domain, type it again and **Save**.

### 8. Check it

- https://rubbishgames.com.au opens the home page with the padlock.
- https://www.rubbishgames.com.au goes to the same site.
- https://rubbishgames.com.au/nothing-here shows the "This page wandered off" page.

## Updating the site later

Edit the files, then commit and push (GitHub Desktop: **Commit to main**, then **Push origin**). GitHub Pages republishes in a minute or two.

### Studio branding

The studio pages follow the Brand Style Sheet in `..\Rubbish Games Branding`. The colours and fonts are at the top of `assets/css/studio.css`. It also sets the case (headings lowercase, subheadings and buttons uppercase), so write the HTML with normal capitals.

If the logos or fonts change, run this again (Python with Pillow); it copies them in and remakes the tab icons and share card:

```powershell
python tools/build_branding.py "..\Rubbish Games Branding"
```

The Tiny Conquerors page keeps its own look: `site.css`, Fredoka and its own share card (`assets/img/og-card.jpg`). Only its header and footer follow the studio: the same logo, menu, colours and Jost. If you change the header or footer in `studio.css`, make the same change in `site.css`.

### When the Steam page is live

1. In `index.html`, `games/index.html` and `tiny-conquerors/index.html`, find the greyed-out **Wishlist on Steam** buttons (`soon-off`) and replace each whole `<span ...>...</span>` with `<a class="btn" href="https://store.steampowered.com/app/APP-ID/" rel="noopener">Wishlist on Steam</a>`.
2. Move it ahead of the itch.io button if Steam should come first again, and delete the "The Steam page isn't up yet" notice on the game page.
3. Keep the Steam button text-only: Valve's branding rules say the Steam logo must stand alone, not combined with words (PLAN.md section 4). The Discord buttons already carry Discord's official symbol, unaltered.

### Images and video

The press page has words only, and pictures don't link to bigger copies (the studio doesn't want images taken from the site). Keep it that way when adding pictures. The press kit's descriptions are the same words as the Tiny Conquerors page: if you change one, change both.

The five clips in the Tiny Conquerors page's boxes (`assets/video/box-*.mp4`) are made by `tools/encode_box_clips.py` from the same captures as the itch.io page's GIFs; the two steps are at the top of the script.

The Tiny Conquerors page shows the campaign trailer from YouTube (video id `BVAbtmMrgmQ`, added 20 Dec 2026). It is a click-to-play box: the page shows `assets/img/colony-sunset-*` with a play button, and only when the visitor presses play does the script swap in a `youtube-nocookie.com` player, so nothing loads from YouTube before that. Without JavaScript the picture and the "Watch on YouTube" link still show. The privacy page says this; if the trailer changes or goes, update both. To swap the video, change `data-yt-id` and the link in the figure. The older self-hosted 12-second trailer (taken down 14 Dec 2026 because it ends with the Steam logo) is in git at 6f73f64; the original films are in `..\TinyConquerors_Media\Trailers`, and `tools/encode_clip_with_sound.py` encodes one for the site. For a folder of frames with no sound, use `tools/encode_video.py`.


`tools/build_images.py` (Python with Pillow) and `tools/encode_video.py` (run by Blender) made the files in `assets/`. They read the art in `..\TinyConquerors_Art` and never change it.

## Fonts

All are under the SIL Open Font License 1.1 and used unmodified. The licences are in `assets/fonts/`.

- Darumadrop One, © 2020 The Darumadrop One Project Authors
- Silkscreen, © 2001 The Silkscreen Project Authors
- Jost, © 2020 The Jost Project Authors
- Fredoka, © 2016 The Fredoka Project Authors (Tiny Conquerors page only)

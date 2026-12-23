# Static Line website

The `gh-pages` branch builds the [public site](https://breakthrough.github.io/Static-Line-Game/). The `main` branch is for game releases, the [credits](https://github.com/Breakthrough/Static-Line-Game/blob/main/CREDITS.md) and the [license](https://github.com/Breakthrough/Static-Line-Game/blob/main/LICENSE).

## Preview from the repository root

Use Python 3.13 with the packages in `website/requirements.txt`. With uv, run the following commands.

```sh
uv run python check_ascii.py
uv run --with-requirements website/requirements.txt python website/build.py
uv run python check_ascii.py _site
uv run python -m http.server 8080 --bind 127.0.0.1 --directory _site
```

Open [the local preview](http://127.0.0.1:8080/). The build checks links and the credits, then replaces the generated `_site/` directory.

## Updating the site

- Edit `site.json` for the release status, community invite, screenshots and credits. The press kit uses the same credits as the web page.
- For a new Windows release, check the uploaded player ZIP against the tested copy. Update `version`, `release.installer_url`, `release.installer_size` and `release.sha256` together. The checksum covers the complete download, including the installer. Set `release.verified_publisher` to the exact publisher verified on the extracted installer, or leave it empty for an unsigned release. Run the preview checks before pushing to `gh-pages`.
- `films` lists the trailers on the home page. Each `slug` needs an MP4 and an ASCII VTT file with that name in `assets/video/`.
- Keep the full-resolution stills and logos in `press/` and web assets in `assets/`. Include the font license notices when updating fonts.
- The build compresses the four source fonts to WOFF2. The Steam branch screenshot lives at `assets/img/steam-upcoming.png`. The credits page no longer lists the standalone press archive.
- The Download page uses a required ownership checkbox. It submits no personal data and cannot enforce access to a public GitHub release. Keep the download disabled by leaving `release.status` set to `pending` until the ZIP is verified.
- The workflow checks filenames and ASCII text, including captions and text in ZIPs. Images, fonts and video keep their binary formats.
- A push to `gh-pages` builds and deploys the public site through GitHub Actions. Pull requests run the checks without publishing. To rebuild manually, select `gh-pages` when running the workflow.

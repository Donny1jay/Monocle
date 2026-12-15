# Monocle website

Plain files, no build step, no tracking. Works with scripts off.

## Try it on your own computer

    python -m http.server 8080 --directory website

Open http://localhost:8080. To try it on your phone, join the same Wi-Fi and open http://YOUR-PC-ADDRESS:8080.

## Put it on GitHub (the owner does this; nothing here uploads anything)

1. Make a GitHub repository and upload the contents of this `website` folder, **except `downloads/`** (the files are large).
2. In the repository's Settings, Pages, choose the main branch.
3. Make a Release and attach `downloads/Monocle.apk` and `downloads/Monocle-windows.zip`. Releases take files up to 2 GiB.
4. Edit `js/config.js`: set `apkUrl` and `windowsUrl` to the Release file links, and `siteUrl` to the Pages address.
5. Make the code: `pip install segno`, then `python tools/make_qr.py https://YOURNAME.github.io/REPO/`. Scan it with a phone before publishing.
6. After each new build run `python tools/prepare_release.py`, upload the new files, and paste the new fingerprints into `js/config.js`.

Google starts checking apps installed from outside its store around January to March 2027, so a download from this page may need an extra step for strangers after that. See Research/batches/B20_website.md.

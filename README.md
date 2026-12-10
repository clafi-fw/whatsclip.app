# whatsclip.app

The site of WhatsClip, the clipboard viewer built with
[ClaFi - Clarity First the Framework](https://github.com/clafi-fw/cpp). Plain HTML, CSS and
JavaScript, served by GitHub Pages from the root of `main`; nothing is built.

- `index.html` - the start page: what WhatsClip does, one panel per feature, and the downloads.
- `install.html` - the install guide: both systems, checking a download, the settings folder,
  removing, and where the sources are.
- `assets/site.js` - asks GitHub for the newest `WhatsClip-v*` and `Themes-v*` releases of
  clafi-fw/cpp and writes the version, links, sizes and checksums into the pages. The pages as
  written name 0.1.0 and stay that way when GitHub cannot be reached.
- `assets/illustrations.*` - drawn stand-ins for screenshots; see [shots/README.md](shots/README.md).
- `assets/language.js` selects the first supported browser language and remembers a manual
  choice across pages. English is also available directly in the HTML when scripts are disabled.
- `assets/translations.js` holds the messages for European Portuguese, Spanish, German,
  French, Russian and Simplified Chinese. Message keys match the HTML's `data-i18n`
  attributes. In a translated sentence, `{1}` is the first inline element in the English
  sentence, `{2}` the second. Keep each placeholder when moving a link, filename or version
  number within a translation.

A new WhatsClip release needs no change here.

## Field-test layouts

| Start page | Feature navigation | Install guide |
| --- | --- | --- |
| [Original](https://whatsclip.app/) | Select a feature in the side tab strip on desktop. | [Original guide](https://whatsclip.app/install.html) |
| [Gallery](https://whatsclip.app/gallery/) | Browse screenshot cards by category. | [Gallery guide](https://whatsclip.app/gallery/install.html) |
| [Outline](https://whatsclip.app/outline/) | Scroll through every feature in one list beside the download controls. | [Outline guide](https://whatsclip.app/outline/install.html) |

The URL selects the layout. All three use the same translations, screenshots and release data.
After editing the main HTML pages, run `python tools/render-layouts.py` with
`beautifulsoup4` installed and commit the refreshed pages in `gallery/` and `outline/`.
GitHub Pages serves those files directly.

## Publishing

1. Settings - Pages: deploy from a branch, `main`, folder `/ (root)`.
2. The domain, at the registrar - the apex points at GitHub Pages, `www` at the account's Pages host:

   | Type  | Name  | Value |
   |-------|-------|-------|
   | A     | @     | 185.199.108.153 |
   | A     | @     | 185.199.109.153 |
   | A     | @     | 185.199.110.153 |
   | A     | @     | 185.199.111.153 |
   | AAAA  | @     | 2606:50c0:8000::153 |
   | AAAA  | @     | 2606:50c0:8001::153 |
   | AAAA  | @     | 2606:50c0:8002::153 |
   | AAAA  | @     | 2606:50c0:8003::153 |
   | CNAME | www   | clafi-fw.github.io |

   The domain is registered at Cloudflare, so the records live in its DNS. Each one is set to
   DNS only (grey cloud) - through Cloudflare's proxy GitHub cannot issue the certificate.

3. The account's Settings - Pages (github.com/settings/pages): verify `whatsclip.app`, so no other
   account can claim it.
4. Once the certificate is issued, tick Enforce HTTPS. A `.app` domain is reachable over HTTPS only.

## Trying it locally

`python -m http.server` in this folder, then http://localhost:8000.

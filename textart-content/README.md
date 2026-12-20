# Text Art content

Template packs, pictures and word lists that the Text Art apps (iOS and Android) download when they are first opened.

- `manifest.json` lists every file with its size, SHA-256, locales and version. The apps refuse a file that does not match.
- `packs/` templates by occasion, `words/` positive words for the name card, `bg/` backgrounds (`_s` is the small preview), `art/` transparent pictures.
- `tools/` the scripts that make all of it. After a change run `make_manifest.py` last.

## Credits

Every picture here is computed or drawn by the scripts in `tools/`. No stock photo and no third-party artwork is used. The backgrounds look like photos, but they are rendered.

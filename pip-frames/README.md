# Frame art for PIP Camera (Android and iOS)

`v1/<frame id>.webp` is the art of one picture frame; `v1/frames.json` lists the size and SHA-256 of every file.
The apps download a frame when it is first used and keep it. Published apps check the hash, so never change or
delete a file in an existing version folder: put changed art in a new folder (`v2`, ...).

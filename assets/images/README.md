# Vehicle images
`volt-s1.png`, `volt-cargo.png`, `volt-s1-lite.png`, `volt-s2-pro.png` are the normalised images the app uses:
800 x 600 (4:3) transparent PNG, transparent margins trimmed, one visual height, wheels on a shared ground line.
`originals/` holds the untouched source files. To re-run normalisation after replacing an image:
copy the new file over the matching name in `originals/`, then run `python tools/optimize_images.py`.
(`originals/volt-s1.jpg` is an empty 0-byte file from the upload and is not used.)
If a file is missing, the app falls back to the SVG illustration.

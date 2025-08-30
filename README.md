# 2025-sourmash-shuffle-manifest

retrieve and shuffle sourmash manifests

Motivation: see https://github.com/sourmash-bio/sourmash/issues/3801

Usage:

```
./shuffle-manifest.py podar-ref.zip -o mf.csv
```

To update the manifest in a zipfile, something like
```
cp mf.csv SOURMASH-MANIFEST.csv
zip -r podar-ref.zip SOURMASH-MANIFEST.csv
```
should work. Then
```
sourmash sig describe podar-ref.zip | grep ^signature: | head
```
should show a shuffled order.

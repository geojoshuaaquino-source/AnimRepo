# PinoyMoviePedia standalone extension feed

This directory is an independent AniRepo-compatible feed. It has its own signing identity so it does not alter or mix with the existing AnimRepo APK collection.

## Add to Animiru

Repository configuration URL:

`https://raw.githubusercontent.com/geojoshuaaquino-source/AnimRepo/main/pinoymoviepedia/repo.json`

## Build

The root workflow `.github/workflows/pinoymoviepedia.yml` clones the upstream Aniyomi extension source, applies the maintained playback patch, builds only the PinoyMoviePedia module, verifies the APK certificate fingerprint, and publishes the APK plus index files here.

## Required GitHub Actions secrets

Configure these secrets in the parent repository settings:

- `SIGNING_KEY`: base64-encoded JKS keystore
- `ALIAS`: `pinoymoviepedia`
- `KEY_STORE_PASSWORD`: generated keystore password
- `KEY_PASSWORD`: generated key password

Never commit the keystore or passwords.

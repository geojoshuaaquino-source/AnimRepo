# AnimRepo audit — 2026-12-20

## Scope and test standard

This audit checked the repository catalog, file references, every APK archive, the APK v2 signing-certificate fingerprint, upstream source metadata, reported defects, and source-host URL configuration.

A passing APK file check does **not** establish that the source site's search, episode listing, or video playback works. Those behaviours need live in-app tests in Animiru.

## Catalog and repository integrity

- Original fork contained 98 extension records.
- All 98 APK files and 98 icon files existed, and the original catalog referenced each exactly once.
- The catalog used Extensions-lib v16 for all 98 entries. Animiru v0.19.0+ supports lib v16.
- The fork's APK and icon URLs now resolve to files in this repository, rather than the upstream owner's CDN.
- `repo.json` now points its `index_v2` property to the fork's `index.v2.json`.
- The generated `index.v2.json` is valid JSON and retains the source IDs and extension metadata.
- The malformed binary `index.pb` was removed; it is not referenced.
- The fork does not auto-sync with upstream.

## APK checks

All 98 APK files were fetched and inspected as ZIP archives. All 98 had:
- A readable ZIP end-of-central-directory record and central directory.
- Valid local-file headers and in-bounds entries.
- An `AndroidManifest.xml`.
- At least one `classes*.dex` file.
- A structurally valid APK v2 signing block.

The certificate SHA-256 was then extracted from each APK's v2 signing data and compared with the repository's pinned fingerprint:

`c7ebe223044970f2f9738f600dc25c180d3ed03994e088aaf5709338c57b93af`

**90 APKs matched. Eight did not.** All eight mismatching APKs shared this different certificate fingerprint:

`62397e6837d2cdb43d1821599c8bb462fddc10bd0c027b725868071c53003317`

They have therefore been removed from the published `index.json`, `index.min.json`, and `index.v2.json` catalogs. Their APK and icon files are retained in the repository, but are not advertised for installation until they are rebuilt/re-signed with the repository's pinned key.

### Temporarily withheld extensions

| Extension | Package |
|---|---|
| Zanora | `eu.kanade.tachiyomi.animeextension.en.zanora` |
| ZinkMovies | `eu.kanade.tachiyomi.animeextension.en.zinkmovies` |
| ZoroTv | `eu.kanade.tachiyomi.animeextension.en.zorotv` |
| ReAnime | `eu.kanade.tachiyomi.animeextension.es.reanime` |
| DesiDubAnime | `eu.kanade.tachiyomi.animeextension.hi.desidubanime` |
| SubDubAnime | `eu.kanade.tachiyomi.animeextension.hi.subdubanime` |
| Toonhub4u | `eu.kanade.tachiyomi.animeextension.hi.toonhub4u` |
| WatchAnimeWorld | `eu.kanade.tachiyomi.animeextension.hi.watchanimeworld` |

This is a trust-key mismatch, not proof that the extension code is malicious. The safe resolution is to rebuild and sign these APKs with the intended repository key, then verify their certificates before listing them again.

## Known upstream source issues

These issues require source-code changes and newly built APKs; changing index metadata alone is insufficient.

- **WIT ANIME:** an open upstream report says anime titles load but episode playback fails: [source issue #77](https://github.com/salmanbappi/sb-extensions-source/issues/77).
- **Dflix:** an open report requests a move from `dflix.discoveryftp.net` to `movies.discoveryftp.net/m`: [source issue #66](https://github.com/salmanbappi/sb-extensions-source/issues/66). The current extension still points at the old host.
- **Bas play:** an open report requests `http://10.20.30.40/`: [source issue #67](https://github.com/salmanbappi/sb-extensions-source/issues/67). That is a private-network address, so it must not be assumed to work for general internet users.

## Private-network-only source addresses

The following catalog entries point to RFC1918 private addresses and will not normally be reachable over the public internet:

- BDIX Live TV — `172.16.29.28`
- DhakaFlix 2 — `172.16.50.10`
- ICC FTP — `10.16.100.244`
- Bijoy — `10.20.30.50`
- Live Sports — `10.20.30.40`
- Mango Live TV — `10.114.130.254`

These may be intentional for users on the relevant ISP/LAN. They were not deleted.

## Catalog/source version drift

Nine published version codes are ahead of the checked-in source module metadata:

| Extension | Source build versionCode | Catalog APK versionCode |
|---|---:|---:|
| Anikoto | 67 | 87 |
| AgniSYS | 11014 | 11018 |
| Amader FTP | 1017 | 1021 |
| Fanush | 1016 | 1020 |
| Bijoy | 1013 | 1017 |
| RoarZone | 1021 | 1025 |
| AnimeSogo | 26 | 46 |
| AnimeSuge | 14 | 34 |
| AniWave (Unoriginal) | 27 | 47 |

These are metadata differences between the published APKs and the checked-in source snapshot. The catalog version was not downgraded; doing so would risk presenting older version metadata for a newer APK.

## Upstream CI limitation

The latest upstream source CI run on 2026-12-20 succeeded, but its build matrix contained only `:src:all:lunar:assembleRelease`. It did not rebuild all 98 extensions, so that green run cannot be treated as a full-repository health check.

## Not yet verified

- Actual installation of all 90 listed extensions in Animiru.
- Search results, title pages, episode lists, video extraction, subtitles, and playback for every source.
- Full APK signature cryptographic verification with Android's `apksigner`. This audit compared the embedded v2 signer certificate's SHA-256 fingerprint with the pinned repository value; it did not validate each APK content digest/signature with `apksigner`.
- Whether every public source domain remains operational from the user's network and region.

## Result

The repository structure and the 90 retained APKs pass the checks described above. Eight APKs are withheld for signing-key mismatch. Several source sites remain known-broken or network-restricted, and no claim is made that every retained extension works end to end.


## Follow-up metadata corrections

- The AllAnime catalog homepage was inconsistent with the source module's configured default: it pointed to `youtu-chan.com`, which currently serves gaming articles. The catalog's AllAnime homepage metadata now points to the source's configured default `https://allmanga.to/anime`. This updates the display/homepage field only; it does not alter the installed APK.
- The v2 index was regenerated directly from the legacy catalog's string-valued source IDs and then converted to unquoted decimal literals. This preserves all 64-bit IDs exactly; parsing those IDs through JavaScript Number first would silently round them.
- WIT ANIME issue #77 remains open, but upstream commits on December 17–18, 2026 changed source URL handling, 404 handling, Mega stream decryption, and HTTP 429 backoff. A v16.78 WIT ANIME release build completed successfully on December 18, 2026. This suggests the reported issue was actively addressed; actual playback remains untested here.

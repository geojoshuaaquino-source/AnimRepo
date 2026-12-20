# <p align="center">AnimRepo</p>

Community-maintained fork of [SalmanBappi Extensions](https://github.com/salmanbappi/extensions-repo) for Animiru, Aniyomi, and AniZen.

<p align="center">
  <a href="https://raw.githubusercontent.com/geojoshuaaquino-source/AnimRepo/main/index.min.json">
    <img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fgeojoshuaaquino-source%2FAnimRepo%2Fmain%2Findex.min.json&query=%24.length&label=Total%20Extensions&style=for-the-badge&color=7c3aed&logo=android" alt="Total Extensions" />
  </a>
  <a href="https://github.com/salmanbappi/sb-extensions-source/actions/workflows/build_push.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/salmanbappi/sb-extensions-source/build_push.yml?branch=master&label=Upstream%20CI&style=for-the-badge&logo=github-actions" alt="Upstream CI Build Status" />
  </a>
  <a href="https://discord.gg/G6g4vBmcXp">
    <img src="https://img.shields.io/badge/Discord-Join%20Community-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord Community" />
  </a>
  <a href="https://github.com/salmanbappi/extensions-repo">
    <img src="https://komarev.com/ghpvc/?username=salmanbappi-extensions-repo&label=Views&color=7c3aed&style=for-the-badge" alt="Repository Views" />
  </a>
</p>

<p align="center">
  Community-maintained fork of SalmanBappi's extension repository. The published catalog currently lists 90 extensions. Eight APKs are temporarily withheld because their embedded signing-certificate fingerprint does not match this repository's pinned signing key. The catalog uses Extensions-lib v16 packages; Animiru v0.19.0+ includes support for this library version. This confirms API-level compatibility, not that every site's scraper and video host currently works.<br>
  The original packages are built and signed upstream. This fork mirrors the catalog and APK/icon assets; it does not rebuild, re-sign, or runtime-test them.
</p>

---

## 📲 Setup Guide

Add this repository to your app in a few quick steps:

```mermaid
graph TD
    A[Open Application] --> B[Settings ➔ Browse]
    B --> C[Extension Repositories]
    C --> D[Tap Add Repository]
    D --> E[Paste Repository URL]
    E --> F[Browse & Install Extensions]
    style A fill:#7c3aed,stroke:#2563eb,stroke-width:2px,color:#fff
    style F fill:#10b981,stroke:#059669,stroke-width:2px,color:#fff
```

### Repository URLs

Depending on your client, you can use any of the following endpoints:

| Format / Target | URL |
| :--- | :--- |
| **Primary Index** | `https://raw.githubusercontent.com/geojoshuaaquino-source/AnimRepo/main/index.min.json` |
| **Metadata Endpoint (`repo.json`)** | `https://raw.githubusercontent.com/geojoshuaaquino-source/AnimRepo/main/repo.json` |
| **Web Catalog** | [GitHub repository](https://github.com/geojoshuaaquino-source/AnimRepo) |

**Audit report:** [AUDIT.md](./AUDIT.md)

**Animiru v2 index:** `https://raw.githubusercontent.com/geojoshuaaquino-source/AnimRepo/main/index.v2.json`

#### Instructions:
1. Open **Animiru**, **AniZen**, or **Aniyomi**.
2. Navigate to **Settings** ➔ **Browse** ➔ **Extension repositories**.
3. Tap **Add repository** (+ icon) and paste the Primary Index URL:
   ```text
   https://raw.githubusercontent.com/geojoshuaaquino-source/AnimRepo/main/index.min.json
   ```
4. Head back to the **Extensions** tab to search, install, and update your sources.

---

## 💬 Community & Support

Need assistance, want to request an extension, or looking to report a broken source? Join our official Discord community:

<p align="center">
  <a href="https://discord.gg/G6g4vBmcXp">
    <img src="https://img.shields.io/badge/Discord-Join%20Community%20Server-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord Server" />
  </a>
</p>

---

## 🛠️ Repository Specifications

| Specification | Value / Details |
| :--- | :--- |
| **Source Monorepo** | [salmanbappi/sb-extensions-source](https://github.com/salmanbappi/sb-extensions-source) |
| **Upstream Repo** | [salmanbappi/extensions-repo](https://github.com/salmanbappi/extensions-repo) |
| **API Architecture** | Extensions-lib API v16 baseline; Animiru v0.19.0+ supports lib v16 |
| **Languages Supported** | English (`en`), Bangla / BDIX (`bn`), Hindi (`hi`), Multi-language (`all`), Arabic (`ar`), Spanish (`es`) |
| **Automation Engine** | Upstream source CI via GitHub Actions; this fork does not run the build pipeline |
| **Signing** | Upstream signing-key fingerprint preserved in repository metadata; APK signatures not independently audited here |

---

## ⚙️ Maintenance & Lifecycle

The upstream source repository's CI rebuilds changed extension modules and publishes updated packages to the upstream repository. This fork does not sync automatically. To keep it current, updates must be synchronized from upstream and the fork-specific index URLs and metadata must be preserved or reapplied.

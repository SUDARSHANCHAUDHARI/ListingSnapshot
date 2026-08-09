<h1 align="center">ListingSnapshot</h1>

<p align="center">Versions your Play/App Store listing text over time and diffs changes</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Versions your Play/App Store listing text over time and diffs changes. Point it at a file or a folder of listing text (title.txt, short.txt, full.txt, whatever). Stdlib only. Store: ~/Documents/ListingSnapshots/<app>/<timestamp>/

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="ListingSnapshot screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/ListingSnapshot.git
cd ListingSnapshot
```

## Usage

```bash
python3 listing_snapshot.py snap <file_or_dir> --app MyApp
python3 listing_snapshot.py diff --app MyApp          # diff latest two snapshots
python3 listing_snapshot.py list --app MyApp
python3 listing_snapshot.py --about
```

## Requirements

- Python 3 (standard library only — no dependencies)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**ListingSnapshot** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).

# LUGA — Living Universal Game Architecture

**LUGA Core 0.1** is the first local-first foundation for game inventory and analysis. It is designed to grow into a modular Android-oriented game compatibility and optimization system.

> This release is an inventory/scanning foundation. It is not a universal EXE-to-APK converter and does not modify game files.

## Current capabilities

- Recursively inventories a game directory.
- Classifies common texture, model, audio, video, archive, executable and configuration files.
- Computes SHA-256 hashes in 1 MiB blocks.
- Stores file metadata in a local SQLite manifest.
- Reuses hashes when file size and modification time are unchanged.
- Produces a category and storage report.

## Run in Termux

```sh
pkg install python
unzip LUGA-Core-0.1.zip
cd LUGA
python -m luga scan /path/to/game --db luga.db
python -m luga report --db luga.db
```

Or install the package in editable mode:

```sh
python -m pip install -e .
luga scan /path/to/game --db luga.db
luga report --db luga.db
```

## Safety and design principles

- Original game files are read-only during scanning.
- Never overwrite originals during future conversion stages without verification and rollback.
- Prefer existing compatible ports and mature runtime components over rebuilding them.
- Treat compatibility as game-, engine-, API- and device-specific; do not promise every game will run.
- Use deterministic tools for file processing; AI should orchestrate and explain, not replace integrity checks.

## Planned modules

| Module | Responsibility |
|---|---|
| Game Intelligence | Engine, architecture, API, dependency and asset analysis |
| SizeForge | Format-aware asset optimization and packaging |
| StreamForge | Resumable, low-storage batch processing |
| UCT | Compatibility translation orchestration |
| LITE | Input mapping for supported runtime/container paths |
| NIGHTSHIFT | Runtime and graphics optimization profiles |
| MCE / PBRE | Memory, scheduling and resource preparation |

These are roadmap items, not implemented features in 0.1.

## Development

Run tests with:

```sh
python -m unittest discover -s tests -v
```

Python 3.10+ is required. Android/Termux is the initial target environment.

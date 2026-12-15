# Creepy Crawlers

Creepy Crawlers is a small Python command-line project for organizing information about people and their online footprints. The current version lets you create profiles and save identifiers such as email addresses, phone numbers, and usernames in a local SQLite database.

> **Current scope:** Despite the name, the program does not crawl websites or search the internet. Identifiers are entered by the user and stored locally.

## What it can do now

- Create named profiles, each with a unique ID.
- List profiles and select one by its ID.
- Add identifiers to the selected profile. Identifier types are free-form (for example, `email`, `phone`, or `username`).
- List saved identifiers and see whether each is marked verified or unverified. New identifiers start as unverified.
- Persist profiles and identifiers in SQLite across program runs.
- Keep identifiers attached to their profile in the database.

## Getting started

### Requirements

- Python 3
- No third-party packages are currently required; the project uses Python's standard library, including `sqlite3`.

### Run

From the project directory, run:

```bash
python3 main.py
```

On some systems, use `python main.py` instead.

The program creates `database/creepy_crawlers.db` automatically when it starts. Use the numbered menu to create a profile, list profiles, select a profile by its displayed ID, then manage that profile's identifiers.

## Planned direction

The original project notes describe a broader investigation organizer. They sketch this relationship:

```text
Profile (person)
└── Identifiers
└── Investigations
    └── Findings
```

Based on those notes, intended future work includes:

- Organizing investigations under profiles.
- Recording findings within investigations.
- Expanding the existing `Finding` model into usable functionality.
- Further developing profiles as a way to organize a person's known information and footprint.

These are plans suggested by the project notes, not features that are implemented yet. The notes do not specify a timeline or detailed requirements for them.

## Current limitations

- This is an early command-line prototype.
- There is no web crawling, online lookup, or automated verification.
- Profiles and identifiers can be created and listed, but the menu does not currently offer editing or deletion.
- Investigation and finding management is not implemented.
- There are no automated tests or installation/dependency setup files yet.

## Project layout

```text
.
├── main.py                    # Command-line menu
├── managers/
│   ├── profile_manager.py     # Profile and identifier operations
│   └── storage_manager.py     # SQLite persistence
├── models/
│   ├── profile.py             # Profile data model
│   ├── identifier.py          # Identifier data model
│   └── finding.py             # Placeholder for future finding functionality
└── database/
    └── creepy_crawlers.db     # Created/used by the application
```


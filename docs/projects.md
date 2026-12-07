# Highlighted projects

Open projects worth knowing, using and contributing to.

## Imagery and mapping

- **[OpenAerialMap](https://imagery.hotosm.org)** (HOT) — open imagery catalog on STAC, with a global tile layer for OSM editors and an offline packager.
- **[fAIr](https://fair.hotosm.org)** (HOT) — AI that suggests buildings and roads from OAM imagery; predictions validated by humans in [MapSwipe](https://mapswipe.org).
- **[Drone Tasking Manager](https://drone.hotosm.org)** (HOT) — flight plans so local communities can capture their own imagery.
- **[Tasking Manager](https://tasks.hotosm.org)** and **[Field Tasking Manager](https://field.hotosm.org)** (HOT) — remote and field mapping coordination.
- **[MapRoulette](https://maproulette.org)** (OSM US) — many small, focused fixes, one feature per task; best for experienced mappers. See [MapRoulette in disaster response](#maproulette-in-disaster-response).
- **[GeoLibre](https://geolibre.app/)** — browses Vantor open data.
- **[maxar-oam](https://github.com/yercizenler/maxar-oam)** (Yer Çizenler) — scripts to download, mosaic and prepare Maxar/Vantor scenes for OAM.

## MapRoulette in disaster response

[MapRoulette](https://maproulette.org) turns an [Overpass](https://learn.maproulette.org/en-US/documentation/using-overpass-to-create-challenges/) query or a GeoJSON file into a *challenge*: hundreds of small tasks, each about one feature. The Tasking Manager splits an *area* into squares to trace from imagery; MapRoulette serves *single fixes*, which makes it a good fit for checking and merging data that already exists. It is free, open source and run by [OSM US](https://openstreetmap.us/news/2026/01/maproulette-and-osmcha-become-programs/).

**Who it's for.** Tasks are short, but crisis challenges often mean imports, validation or JOSM workflows. During the 2023 Türkiye response, the wiki noted that some efforts "might require familiarity with Maproulette and specific editing workflows". If you're new, start with the Tasking Manager and [MapSwipe](https://mapswipe.org/).

**How it has been used**

| Response | What MapRoulette did | Source |
|---|---|---|
| Türkiye–Syria earthquake, 2023 | Yer Çizenler loaded damaged buildings, digitized from restricted imagery, into challenges so mappers could merge them with OSM | [OSM Wiki](https://wiki.openstreetmap.org/wiki/2023_Turkey_Earthquakes) |
| Türkiye–Syria earthquake, 2023 | Pharmacies, bakeries, clinics, supermarkets and banks from an open dataset were merged with OSM, task by task | [OSM Wiki](https://wiki.openstreetmap.org/wiki/2023_Turkey_Earthquakes) |
| Türkiye–Syria earthquake, 2023 | Tasks kept up to date as new open data came in: building damage, temporary sites, health facilities | [OSM diary](https://www.openstreetmap.org/user/unen/diary/401005) |
| Hurricane Beryl and Pacific hurricanes, Mexico, 2024 | HOT mapped shelters (`#2024_mxqroo_shelters`) | [HOT activations](https://wiki.openstreetmap.org/wiki/Organised_Editing/Activities/Humanitarian_OpenStreetMap_Team) |
| Belize wildfires, 2024 | HOT located buildings exposed to the fires (`#belizefires24`) | [HOT activations](https://wiki.openstreetmap.org/wiki/Organised_Editing/Activities/Humanitarian_OpenStreetMap_Team) |
| Mexico floods, 2025 | Listed as a tool for HOT's response (`#2025_HM_MX_FL`) | [HOT activations](https://wiki.openstreetmap.org/wiki/Organised_Editing/Activities/Humanitarian_OpenStreetMap_Team) |

**Features that help in a crisis**

- **[Cooperative challenges](https://learn.maproulette.org/en-US/documentation/creating-cooperative-challenges/)**: prepared edits (for example damaged buildings or new POIs) open in JOSM; a person checks each one before it's uploaded.
- **[Tag fix](https://learn.maproulette.org/en-US/documentation/tag-fix-challenges/)**: approve, reject or edit a suggested tag change, such as marking a building as collapsed.
- **[Task priority rules](https://learn.maproulette.org/en-US/documentation/task-priority-rules/)**: serve the hardest-hit area or the most important feature types first.
- **[Virtual challenges](https://learn.maproulette.org/en-US/documentation/editing-virtual-challenges/)**: draw around the tasks in one town and share just those.
- **[Review](https://learn.maproulette.org/en-US/documentation/reviewing/)**: experienced reviewers approve or reject finished tasks.

As with any import, follow the [Import guidelines](https://wiki.openstreetmap.org/wiki/Import/Guidelines), use only data whose license allows it (see [Licensing](licensing.md)), and coordinate with HOT and the local community before you publish a challenge.

## Data

- **[HDX](https://data.humdata.org)** and **[HDX HAPI](https://data.humdata.org/hapi)** — humanitarian datasets and a free API.

## Offline

- **[Project NOMAD](https://github.com/Crosstalk-Solutions/project-nomad)** — offline server with local AI, Wikipedia and maps.
- **[Internet-in-a-Box](https://internet-in-a-box.org/)** and **[Kiwix](https://kiwix.org/)** — offline libraries.
- **[Protomaps](https://protomaps.com/)** — the whole world map in one file.

!!! info "Add yours"
    Built something that helps in crises? Open a pull request on this page.

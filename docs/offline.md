# Working offline

In a large disaster the internet often goes down exactly when you need it. Online maps, Wikipedia and cloud AI assistants stop working. Prepare **before** the crisis: download what you need while you are still connected.

## A field bundle

| Need | Tool | Notes |
|---|---|---|
| Basemap on laptop / server | [Protomaps](https://protomaps.com/) `.pmtiles` extract | One file, no tile server needed. Map data is OpenStreetMap: credit it (ODbL). |
| Navigation on phone | [CoMaps](https://www.comaps.app/), [Organic Maps](https://organicmaps.app/), [OsmAnd](https://osmand.net/) | Download regions in advance. CoMaps [guided rescuers offline](https://www.comaps.app/media-coverage/2026-08-26/hotosm-comaps-venezuela/) in Venezuela in 2026. |
| GIS in the field | [QGIS](https://qgis.org/) + [QField](https://qfield.org/) | Copy imagery files (GeoTIFF) and OSM extracts to the device. |
| Data collection | [ODK](https://getodk.org/), [KoboToolbox](https://www.kobotoolbox.org/) | Collect offline, sync later. HOT's Field TM builds on ODK. |
| Imagery for your area | [OpenAerialMap PMTiles Packager](https://packager.imagery.hotosm.org/) | Packs open imagery into one PMTiles or MBTiles file for QGIS, QField or phones. |
| OSM data extracts | [Geofabrik](https://download.geofabrik.de/), [HOT Export Tool](https://export.hotosm.org/) | Shapefile / GeoPackage per area. |
| Offline references | [Kiwix](https://kiwix.org/) ZIM files | Wikipedia, WikiMed, WikiHow, iFixit. |
| This guide | [Download this site](contribute.md#take-it-offline) | Opens from `index.html` with no internet. |

## Ready-made offline kits

| Project | What it bundles | Hardware |
|---|---|---|
| [Project NOMAD](https://github.com/Crosstalk-Solutions/project-nomad) | Local AI chat (Ollama) with document search, Kiwix library, offline Protomaps, Kolibri courses | Linux PC with Docker; 16 GB+ RAM for larger models |
| [Internet-in-a-Box](https://internet-in-a-box.org/) | Wi-Fi library: Wikipedia, medical encyclopedia, OSM maps, Khan Academy | Raspberry Pi |
| [Kiwix Hotspot](https://get.kiwix.org/en/solutions/hotspots/kiwix-hotspot/) | Plug-and-play Wi-Fi with Kiwix content | Raspberry Pi based |

These create a local Wi-Fi network so a whole team can use one box from their phones.

## Local AI for field professionals

Cloud assistants such as Claude need an internet connection. Small open models can run on a laptop with no connection, through tools like [Ollama](https://ollama.com/) or [llama.cpp](https://github.com/ggml-org/llama.cpp).

What they are good for offline:

- Searching and summarizing documents you loaded in advance (manuals, guides, this Redbook).
- Translating messages and forms.
- Drafting situation reports from your notes.

What to keep in mind:

- **Small models make things up.** Use them to find and summarize your own documents, not as a source of facts. Never rely on them for medical or safety-critical decisions without checking the source.
- **The knowledge you load matters more than the model.** Curate a small, trusted document set before you go.
- Field projects so far are prototypes: e.g. offline document search on CPU-only laptops answering in 5–9 seconds ([NeurIPS 2026](https://neurips.cc/virtual/2026/180117)), and a psychological-first-aid assistant over SMS and LoRa ([UNU](https://unu.edu/sites/default/files/2026-09/Poster%20Chatbot%20AI.pdf)).

## Checklist before deployment

- [ ] Offline maps for the area on every phone
- [ ] Latest pre-event imagery and OSM extract on laptops
- [ ] Kiwix ZIMs (Wikipedia + WikiMed in local languages)
- [ ] Local AI model downloaded and tested with your documents
- [ ] ODK / Kobo forms loaded
- [ ] Power: power banks, solar, car chargers

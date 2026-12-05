# Find imagery

Most very high-resolution imagery comes from governments or private companies (Airbus, Vantor, Planet and others), usually through third-party distributors. During disasters some of it is released openly. The sources below are often the only ones available if your government does not share imagery with the public.

## At a glance

!!! warning "Check before you use"
    License information below is a summary and may be outdated. Vantor, Planet, Umbra, Copernicus and Esri terms were last checked in December 2026. It is not legally binding. Always confirm the current license with the provider. See the [disclaimer](disclaimer.md).


| Source | Type | License | OSM tracing | Access |
|---|---|---|---|---|
| [OpenAerialMap](#openaerialmap) | Drone, aerial, satellite; also indexes Vantor, Maxar, Planet and NOAA open data | Per image: CC BY, CC BY-SA or CC BY-NC | Per image ([see below](#openaerialmap)) | Public |
| [Vantor Open Data](#vantor-open-data-program) | Optical satellite, pre/post event | CC BY-NC 4.0 | Yes (per Vantor's protocol) | Public |
| [Planet Disaster Data](#planet) | Optical satellite | CC BY-NC 4.0 | Not specified | Public catalog + on request |
| [Umbra Open Data](#umbra-and-capella-sar) | SAR (radar) | CC BY 4.0 | Usually ([see why](licensing.md#what-each-license-typically-allows)) | Public |
| [Capella Open Data](#umbra-and-capella-sar) | SAR (radar) | CC BY 4.0 | Usually ([see why](licensing.md#what-each-license-typically-allows)) | Public |
| [Copernicus Sentinel](#copernicus) | 10 m optical, SAR | Free and open | Yes | Public |
| [Copernicus EMS](#copernicus) | Maps and damage products | Free maps; raw imagery restricted | Maps only | Public maps |
| [International Charter](#international-charter) | Multi-agency tasking | Restricted | No | Authorized users |
| [NOAA NGS](#others) | Post-event aerial (US) | Public domain | Yes | Public |
| [Esri World Imagery](#esri-world-imagery) | Pre-event basemap | OSM editing allowed | Yes | Public |
| [Bing](#microsoft-bing) | Pre-event basemap | OSM editing allowed | Yes | Public |

The **OSM tracing** column only answers the OSM question. For reports, commercial work or AI training, look up the license in the [Licensing decoder](licensing.md).

!!! tip "Optical or radar?"
    Optical imagery looks like a photo but is useless under clouds or at night. SAR (radar) sees through both, which matters for floods and storms, but needs practice to interpret.

## OpenAerialMap

[OpenAerialMap](https://imagery.hotosm.org/) (OAM) is HOT's open catalog of openly licensed drone and satellite imagery. HOT and [Development Seed](https://developmentseed.org/) rebuilt it in 2025 on STAC, a standard format for imagery catalogs ([v2 announcement](https://www.hotosm.org/en/news/openaerialmap-v2-faster-better-imagery-access-for-humanitarian-mapping/)). The new site is at `imagery.hotosm.org`; the old openaerialmap.org site is still online during the move (checked Dec 2026).

- **One search for most open crisis imagery.** Besides community uploads, OAM indexes the Vantor, Maxar and Planet open data releases and NOAA emergency imagery. Each collection keeps its own license. [Browse imagery](https://imagery.hotosm.org/browse) on a map by area, date and provider.
- **Trace it in your editor.** Add the global layer `https://global.imagery.hotosm.org/{z}/{x}/{y}.png` to iD, JOSM or QGIS. Below zoom 14 it shows a grid of where imagery exists; from zoom 14 it shows the imagery. The old `tiles.openaerialmap.org` service is deprecated ([usage guide](https://docs.imagery.hotosm.org/usage/using-imagery/)).
- **Take it offline.** The [PMTiles Packager](https://packager.imagery.hotosm.org/) packs imagery for an area into one PMTiles or MBTiles file.
- **Check each image's license.** OAM indexes CC BY 4.0, CC BY-SA 4.0 and CC BY-NC 4.0. As [OAM itself notes](https://imagery.hotosm.org/contribute), a non-commercial license alone doesn't allow tracing into OSM; it needs written permission from the provider (Vantor has one, see below).
- **Share imagery.** [Upload](https://upload.imagery.hotosm.org/) files (free sign-in), or, if you already publish to public cloud storage, register your catalog. OAM stores only the metadata; the imagery stays in your storage under your license. See [ways to contribute](https://imagery.hotosm.org/contribute).

OAM imagery feeds [fAIr](https://fair.hotosm.org), HOT's AI-assisted mapping tool. Developers can query the [STAC API](https://api.imagery.hotosm.org/stac) directly; code and docs are on [GitHub](https://github.com/hotosm/openaerialmap) and [docs.imagery.hotosm.org](https://docs.imagery.hotosm.org/).

## Vantor Open Data Program

[Vantor](https://vantor.com/company/open-data-program) (formerly Maxar) releases pre- and post-event satellite imagery under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), and its [Open Data protocol](https://maxar-marketing.s3.amazonaws.com/files/downloads/119757_opendataprotocol_2020_04.pdf) (published by Maxar in 2020) allows tracing into OpenStreetMap. OpenAerialMap indexes it directly, so you can [browse it there](https://imagery.hotosm.org/browse). The data is also on the [AWS Registry of Open Data](https://registry.opendata.aws/vantor-open-data/); the older Maxar event list is at `https://maxar-opendata.s3.amazonaws.com/events/catalog.json`.

Tools: [GeoLibre](https://geolibre.app/) integrates this source ([video](https://www.youtube.com/watch?v=KHWnYTfO_R0)); [maxar-oam](https://github.com/yercizenler/maxar-oam) scripts download, mosaic and prepare scenes for OAM.

## Planet

Planet is responsive during disasters. Contact them through the [disaster data page](https://www.planet.com/disasterdata/). Its released event imagery is catalogued on [source.coop/planet/disasterdata](https://source.coop/planet/disasterdata), which states the imagery is CC BY-NC 4.0 (checked Dec 2026). OpenAerialMap indexes it too. Planet has not said explicitly whether it may be traced into OSM: ask before you do.

## Umbra and Capella (SAR)

[Umbra Open Data](https://registry.opendata.aws/umbra-open-data/) is listed under CC BY 4.0, which allows commercial use and derivatives with attribution (checked Dec 2026). [Umbra](https://umbra.space/) has shaken up the industry with its [licensing approach](https://joemorrison.substack.com/p/how-to-change-an-industry).

[Capella Open Data](https://support.capellaspace.com/what-is-the-capella-open-data-program) is CC BY 4.0 (attribution, plus US sanctions/export rules) and adds disaster imagery as events happen. Both are on AWS.

## Copernicus

[Sentinel-1/2](https://dataspace.copernicus.eu/) imagery is free and open everywhere, at 10 m: too coarse to trace buildings, good for floods, burn scars and large-scale change. If you trace from it or publish it, credit it as "Contains modified Copernicus Sentinel data [year]", as its license requires.

[Copernicus Emergency Management Service](https://mapping.emergency.copernicus.eu/) produces free rapid maps (flood extents, damage grading) 24/7 on activation. It publishes **maps, not raw imagery**: the very high-resolution imagery behind them is only available to authorized users.

## International Charter

During major disasters, space agencies and providers coordinate acquisitions through the [International Charter Space and Major Disasters](https://disasterscharter.org/web/guest/about-the-charter). You can see activations publicly, but data goes only to [authorized users](https://disasterscharter.org/web/guest/how-to-register-as-a-user). [UNOSAT](https://unitar.org/sustainable-development-goals/satellite-analysis-and-applied-research) often turns it into damage assessments published on [HDX](https://data.humdata.org) and [ReliefWeb](https://reliefweb.int).

## Esri World Imagery

Esri allows OSM editors to use its basemap ([wiki](https://wiki.openstreetmap.org/wiki/Esri)). Usually pre-event.

## Microsoft Bing

Bing allows OSM editors to use its basemap ([wiki](https://wiki.openstreetmap.org/wiki/Bing_Maps)). Usually pre-event and often older.

## Others

- **National programs.** Some governments publish orthophotos (aerial photos corrected to line up with the map) or provide them to OSM. See [Country notes](countries.md).
- **[NOAA NGS](https://storms.ngs.noaa.gov/)** flies post-storm aerial imagery in the US, public domain.
- **[Common Space](https://www.commonspace.world/)** is catalyzing an independent, open high-resolution satellite mission for humanitarian use.
- **[Satellogic](https://satellogic.com/2026/11/19/a-new-model-for-earth-observation-a-satellite-built-for-the-public-good/)** announced a satellite built for the public good (November 2026). Check its license terms when data becomes available.

Batu's talk on why imagery is so hard to access: [YouTube](https://www.youtube.com/watch?v=JO0ukEIBMkg).

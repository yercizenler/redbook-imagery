# Find imagery

Most very high-resolution imagery comes from governments or private companies (Airbus, Vantor, Planet and others), usually through third-party distributors. During disasters some of it is released openly. The sources below are often the only ones available if your government does not share imagery with the public.

## At a glance

!!! warning "Check before you use"
    License information below is a summary and may be outdated. It is not legally binding. Always confirm the current license with the provider. See the [disclaimer](disclaimer.md).


| Source | Type | License | OSM tracing | Access |
|---|---|---|---|---|
| [OpenAerialMap](#openaerialmap) | Drone, aerial, satellite | Per image, mostly CC BY | Yes | Public |
| [Vantor Open Data](#vantor-open-data-program) | Optical satellite, pre/post event | CC BY-NC 4.0 | Yes (per Vantor's protocol) | Public |
| [Planet Disaster Data](#planet) | Optical satellite | CC BY-NC 4.0 | Not specified | Public catalog + on request |
| [Umbra Open Data](#umbra-and-capella-sar) | SAR (radar) | Modified CC BY 4.0 | Yes | Public |
| [Capella Open Data](#umbra-and-capella-sar) | SAR (radar) | CC BY 4.0 | Yes | Public |
| [Copernicus Sentinel](#copernicus) | 10 m optical, SAR | Free and open | Yes | Public |
| [Copernicus EMS](#copernicus) | Maps and damage products | Free maps; raw imagery restricted | Maps only | Public maps |
| [International Charter](#international-charter) | Multi-agency tasking | Restricted | No | Authorized users |
| [NOAA NGS](#others) | Post-event aerial (US) | Public domain | Yes | Public |
| [Esri World Imagery](#esri-world-imagery) | Pre-event basemap | OSM editing allowed | Yes | Public |
| [Bing](#microsoft-bing) | Pre-event basemap | OSM editing allowed | Yes | Public |

!!! tip "Optical or radar?"
    Optical imagery looks like a photo but is useless under clouds or at night. SAR (radar) sees through both, which matters for floods and storms, but needs practice to interpret.

## OpenAerialMap

[OpenAerialMap](https://openaerialmap.org) (OAM) was started by the [Humanitarian OpenStreetMap Team](https://www.hotosm.org/) to distribute free-licensed imagery during disasters, and is maintained with [Kontur](https://www.kontur.io/). It clarifies licensing and distributes data efficiently. Volunteers monitor events and upload data. During responses, HOT uses Kontur's [mosaic layer](https://www.kontur.io/solutions/global-orthomosaic-layer/) to edit OSM collaboratively.

OAM v2 was developed by [Development Seed](https://developmentseed.org/) ([announcement](https://www.hotosm.org/en/news/openaerialmap-v2-faster-better-imagery-access-for-humanitarian-mapping/)). In 2026 HOT is rebuilding OAM around STAC ([talk](https://talks.osgeo.org/foss4g-na-2026/talk/JM7QT9/)). Its imagery feeds [fAIr](https://fair.hotosm.org), HOT's AI-assisted mapping tool.

## Vantor Open Data Program

[Vantor](https://vantor.com/company/open-data-program) (formerly Maxar) releases pre- and post-event satellite imagery under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), which [enables](https://maxar-marketing.s3.amazonaws.com/files/downloads/119757_opendataprotocol_2020_04.pdf) tracing into OpenStreetMap. Volunteers usually upload it to OAM. The data is also on AWS Open Data; the event list is at `https://maxar-opendata.s3.amazonaws.com/events/catalog.json`.

Tools: [GeoLibre](https://geolibre.app/) integrates this source ([video](https://www.youtube.com/watch?v=KHWnYTfO_R0)); [maxar-oam](https://github.com/yercizenler/maxar-oam) scripts download, mosaic and prepare scenes for OAM.

## Planet

Planet is responsive during disasters. Contact them through the [disaster data page](https://www.planet.com/disasterdata/). Its released event imagery is catalogued on [source.coop/planet/disasterdata](https://source.coop/planet/disasterdata). Planet [announced](https://www.linkedin.com/posts/andrew-hassanali_dear-humanitarian-colleagues-with-devastating-share-7476409828630921216-avBh/) a CC BY-NC 4.0 license for disaster data, without an explicit statement on OSM use.

## Umbra and Capella (SAR)

[Umbra Open Data](https://registry.opendata.aws/umbra-open-data/) uses a modified CC BY 4.0 license that also allows commercial use and derivatives. [Umbra](https://umbra.space/) has shaken up the industry with its [licensing approach](https://joemorrison.substack.com/p/how-to-change-an-industry).

[Capella Open Data](https://support.capellaspace.com/what-is-the-capella-open-data-program) is CC BY 4.0 (attribution, plus US sanctions/export rules) and adds disaster imagery as events happen. Both are on AWS.

## Copernicus

[Sentinel-1/2](https://dataspace.copernicus.eu/) imagery is free and open everywhere, at 10 m: too coarse to trace buildings, good for floods, burn scars and large-scale change.

[Copernicus Emergency Management Service](https://mapping.emergency.copernicus.eu/) produces free rapid maps (flood extents, damage grading) 24/7 on activation. It publishes **maps, not raw imagery**: VHR imagery behind them is only available to authorized users.

## International Charter

During major disasters, space agencies and providers coordinate acquisitions through the [International Charter Space and Major Disasters](https://disasterscharter.org/web/guest/about-the-charter). You can see activations publicly, but data goes only to [authorized users](https://disasterscharter.org/web/guest/how-to-register-as-a-user). [UNOSAT](https://unitar.org/sustainable-development-goals/satellite-analysis-and-applied-research) often turns it into damage assessments published on [HDX](https://data.humdata.org) and [ReliefWeb](https://reliefweb.int).

## Esri World Imagery

Esri allows OSM editors to use its basemap ([wiki](https://wiki.openstreetmap.org/wiki/Esri)). Usually pre-event.

## Microsoft Bing

Bing allows OSM editors to use its basemap ([wiki](https://wiki.openstreetmap.org/wiki/Bing_Maps)). Usually pre-event and often older.

## Others

- **National programs.** Some governments publish orthophotos or provide them to OSM. See [Country notes](countries.md).
- **[NOAA NGS](https://storms.ngs.noaa.gov/)** flies post-storm aerial imagery in the US, public domain.
- **[Common Space](https://www.commonspace.world/)** is catalyzing an independent, open high-resolution satellite mission for humanitarian use.
- **[Satellogic](https://satellogic.com/2026/11/19/a-new-model-for-earth-observation-a-satellite-built-for-the-public-good/)** announced a satellite built for the public good (November 2026). Check its license terms when data becomes available.

Batu's talk on why imagery is so hard to access: [YouTube](https://www.youtube.com/watch?v=JO0ukEIBMkg).

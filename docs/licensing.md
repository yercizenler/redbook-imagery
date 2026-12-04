# Licensing decoder

Whether you may use an image depends on your use case, where you are, your budget, and many entangled legal systems. If you use imagery without proper rights, the provider can claim copyright infringement.

[Creative Commons licenses](https://creativecommons.org/share-your-work/cclicenses/) usually let people create derivative works from imagery and publish them. Recommended types are listed by the [GEO Data and Knowledge Working Group](https://earthobservations.org/organization/working-groups/geo-data-working-group).

Good background: [GEO licensing guidance](https://gkhub.earthobservations.org/packages/p0zg8-02b56) and Joe Morrison's [The commercial satellite imagery business model is broken](https://joemorrison.medium.com/the-commercial-satellite-imagery-business-model-is-broken-6f0e437ec29d).

## What each license typically allows

!!! warning "Simplified, not legally binding"
    This table is a rough orientation only. The actual license text and any provider terms always take precedence. Check them for every image.


| License | Trace into OSM | Publish maps / reports | Commercial use | Train AI models |
|---|---|---|---|---|
| Public domain / CC0 | Yes | Yes | Yes | Yes |
| CC BY 4.0 | Yes, with attribution | Yes, with attribution | Yes | Yes, with attribution |
| CC BY-NC 4.0 | Only if the provider says so (Vantor does) | Non-commercial only | No | Unclear, ask |
| "OSM editing allowed" basemap (Esri, Bing) | Yes | No, not the imagery itself | No | No |
| Maps-only release (CEMS, UNOSAT) | Use the map's own license; no raw pixels | Usually yes | Check | No pixels to train on |
| Restricted / authorized users (Charter) | No | Only per agreement | No | No |

!!! note "Tracing is a derivative work"
    Features you digitize from imagery are a derivative of it. OSM is published under ODbL and used commercially, so the imagery license must allow that, or the provider must explicitly permit OSM tracing.

## Asking for permission: the OSM waiver template

If an imagery owner is willing to let mappers trace their imagery, the OpenStreetMap Foundation publishes a ready-made [template text for aerial imagery waivers](https://osmfoundation.org/wiki/Licence/Waiver_and_Permission_Templates/Template_text_for_aerial_imagery_waivers). Sending it to a provider is often the fastest way to a clear, written permission.

## Before you use an image

1. Find the license on the image itself, not the platform it is hosted on.
2. Check whether your use (OSM, report, commercial, AI training) is allowed.
3. Keep attribution text with every derivative.
4. If unsure, ask the provider and state your use case in the request.
5. During responses, align with [HOT](https://www.hotosm.org/) on which imagery is cleared for OSM.

## For imagery providers

Release crisis imagery under CC BY 4.0, or at least CC BY-NC with an explicit OSM-tracing clause, so responders can act without legal doubt.

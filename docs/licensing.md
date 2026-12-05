# Licensing decoder

**Quick rule for OpenStreetMap:** public domain and CC0 imagery is safe to trace. Anything else, including CC BY 4.0, is safest with the owner's explicit permission to trace into OSM. If you don't have it, ask first.

Whether you may use an image depends on your use case, where you are, your budget, and many entangled legal systems. If you use imagery without proper rights, the provider can claim copyright infringement.

[Creative Commons licenses](https://creativecommons.org/share-your-work/cclicenses/) usually let people create derivative works from imagery and publish them. For open Earth observation data, the Group on Earth Observations (GEO) recommends only CC0, PDDL or CC BY 4.0, unmodified ([announcement](https://earthobservations.org/news/geo-licensing-guidance-removes-barriers-open-data-sharing)).

Good background: [GEO licensing guidance](https://gkhub.earthobservations.org/records/c3yd5-2s987) and Joe Morrison's [The commercial satellite imagery business model is broken](https://joemorrison.medium.com/the-commercial-satellite-imagery-business-model-is-broken-6f0e437ec29d).

## What each license typically allows

!!! warning "Simplified, not legally binding"
    This table is a rough orientation only. The actual license text and any provider terms always take precedence. Check them for every image.


| License | Trace into OSM | Publish maps / reports | Commercial use | Train AI models |
|---|---|---|---|---|
| Public domain / CC0 | Yes | Yes | Yes | Yes |
| CC BY 4.0 | Usually; OSMF prefers an explicit waiver (see below) | Yes, with attribution | Yes | Yes, with attribution |
| CC BY-NC 4.0 | Only if the provider says so (Vantor does) | Non-commercial only | No | Unclear, ask |
| "OSM editing allowed" basemap (Esri, Bing) | Yes | No, not the imagery itself | No | No |
| Maps-only release (CEMS, UNOSAT) | Use the map's own license; no raw pixels | Usually yes | Check | No pixels to train on |
| Restricted / authorized users (Charter) | No | Only per agreement | No | No |

!!! note "Is my use non-commercial?"
    Not always obvious. A news outlet with ads, a paid consultancy report or a fundraising campaign may count as commercial under CC BY-NC. If in doubt, ask the provider before you publish.

!!! note "Tracing is a derivative work"
    Features you digitize from imagery are a derivative of it. OSM is published under the Open Database License (ODbL) and used commercially, so the imagery license must allow that, or the provider must explicitly permit OSM tracing. The OSMF Licensing Working Group [considers CC BY 4.0 not directly compatible](https://blog.openstreetmap.org/2017/03/17/use-of-cc-by-data/) with ODbL and asks for a waiver. Whether that also applies to tracing from imagery is debated. A written permission removes the doubt.

## Asking for permission: the OSM waiver template

If an imagery owner is willing to let mappers trace their imagery, the OpenStreetMap Foundation publishes a ready-made [template text for aerial imagery waivers](https://osmfoundation.org/wiki/Licence/Waiver_and_Permission_Templates/Template_text_for_aerial_imagery_waivers). Sending it to a provider is often the fastest way to a clear, written permission.

## Before you use an image

1. Find the license on the image itself, not the platform it is hosted on.
2. Check whether your use (OSM, report, commercial, AI training) is allowed.
3. Keep attribution text with every derivative. In OSM, name the imagery in your changeset's `source` or `imagery_used` tag (the iD editor fills in `imagery_used` for you).
4. If unsure, ask the provider and state your use case in the request.
5. During responses, align with [HOT](https://www.hotosm.org/) on which imagery is cleared for OSM.

## For imagery providers

Want responders to use your imagery without legal doubt?

1. **Pick a standard license:** CC BY 4.0, or at least CC BY-NC 4.0, unmodified.
2. **Say yes to OpenStreetMap in writing.** Sign the OSMF [imagery waiver template](https://osmfoundation.org/wiki/Licence/Waiver_and_Permission_Templates/Template_text_for_aerial_imagery_waivers), or add one sentence allowing tracing into OSM.
3. **Release pre-event imagery too.** Mappers need a "before" image to see what changed.
4. **Put it where responders look:** [register it with OpenAerialMap](https://imagery.hotosm.org/contribute), which indexes your catalog and leaves the imagery in your storage, and tell HOT in `#disaster-mapping` on [Slack](https://slack.hotosm.org/) (see [Collaborate with HOT](collaborate.md#6-bring-imagery-to-hot)).

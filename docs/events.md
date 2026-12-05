# Active events

Crises where the [Humanitarian OpenStreetMap Team (HOT)](https://www.hotosm.org/) is mapping, and where open imagery has been released.

!!! info "HOT is our source of truth"
    We list an event here only once HOT, or one of its regional Open Mapping Hubs, has announced an activation. That means a wiki page, a Tasking Manager project or a post on HOT's own channels. We don't run our own responses. We point you to theirs. If HOT hasn't activated, see [report a new event](#report-a-new-event-to-hot).

_Last checked: 5 December 2026. Always confirm the status on the HOT wiki page before you start mapping._

## Ongoing HOT activations

| Event | Started | HOT activation | Hashtag | Open imagery |
|---|---|---|---|---|
| Colombia earthquake | 11 Aug 2026 | [Wiki](https://wiki.openstreetmap.org/wiki/Humanitarian_OSM_Team/Open_Mapping_Hub_-_Latin_America_and_The_Caribbean/Activations/2026_Colombia_Earthquake_Response) | `#2026_LACH_CO_EQ` | See the wiki page |
| DRC Ebola | 18 May 2026 | [Wiki](https://wiki.openstreetmap.org/wiki/Humanitarian_OSM_Team/Open_Mapping_Hub_Eastern_and_Southern_Africa/DRC_Ebola_2026) | `#EbolaDRC2026` | See the wiki page |
| Kenya, Marakwet landslides | 1 Nov 2025 | [Wiki](https://wiki.openstreetmap.org/wiki/Humanitarian_OSM_Team/Open_Mapping_Hub_Eastern_and_Southern_Africa/Activity_timeline/_Chesongoch,_Elgeyo_Marakwet_Landslide_mapping) | `#KenyaMarakwetLandslides` | See the wiki page |

## Recently closed

| Event | Dates | HOT activation | Hashtag |
|---|---|---|---|
| Nepal floods | 26 Aug – 1 Oct 2026 | [Wiki](https://wiki.openstreetmap.org/wiki/Organised_Editing/Activities/Nepal_Floods_2026) | `#nepal-flood-2026-trisuli-bhotekoshi` |
| Indonesia (Flores) earthquake | 15 Aug – 30 Sep 2026 | [Wiki](https://wiki.openstreetmap.org/wiki/Organised_Editing/Activities/Indonesia_Earthquake_2026) | `#FloresEQ` |
| Venezuela earthquake | 25 Jun – 21 Aug 2026 | [Wiki](https://wiki.openstreetmap.org/wiki/Humanitarian_OSM_Team/Open_Mapping_Hub_-_Latin_America_and_The_Caribbean/Activations/2026_Venezuela_Earthquake) | `#2026_LACH_VE_EQ` |
| Thailand floods | 27 Nov 2025 – 24 Jun 2026 | [Wiki](https://wiki.openstreetmap.org/wiki/Organised_Editing/Activities/Thailand_Floods_2025) | `#thaifloods2025` |

For older responses, see HOT's full list on the [Organised Editing page](https://wiki.openstreetmap.org/wiki/Organised_Editing/Activities/Humanitarian_OpenStreetMap_Team).

## Follow HOT to hear about new events

| Channel | Link |
|---|---|
| Activation list (OSM Wiki) | [Organised Editing / HOT](https://wiki.openstreetmap.org/wiki/Organised_Editing/Activities/Humanitarian_OpenStreetMap_Team) |
| Tasking Manager | [tasks.hotosm.org/explore](https://tasks.hotosm.org/explore) |
| HOT Slack, `#disaster-mapping` | [slack.hotosm.org](https://slack.hotosm.org/) |
| HOT news | [hotosm.org/en/news](https://www.hotosm.org/en/news/) |
| HOT events | [hotosm.org/en/events](https://www.hotosm.org/en/events/) |
| Newsletter | [Subscribe](https://mailchi.mp/hotosm.org/stories-of-tech-data-and-local-open-mapping-for-good) |
| Bluesky | [@hotosm.org](https://bsky.app/profile/hotosm.org) |
| LinkedIn | [Humanitarian OpenStreetMap Team](https://www.linkedin.com/company/humanitarian-openstreetmap-team) |
| Facebook | [hotosm](https://www.facebook.com/hotosm) |
| Instagram | [@_hotosm](https://www.instagram.com/_hotosm/) |
| YouTube | [hotosm](https://www.youtube.com/user/hotosm) |
| Mailing list | [hot@openstreetmap.org](https://lists.openstreetmap.org/listinfo/hot) |

More ways to get involved: [Collaborate with HOT](collaborate.md).

## Report a new event to HOT

Something has happened and there's no activation yet? Don't start your own mapping project. Tell HOT:

- email `activation@hotosm.org`, or
- post in `#disaster-mapping` on the [HOT Slack](https://slack.hotosm.org/) (free sign-up).

Email from outside HOT is moderated by volunteers, so Slack is usually faster when it's urgent.

HOT's [Activation Working Group](https://wiki.openstreetmap.org/wiki/Humanitarian_OSM_Team/Working_groups/Activation) decides whether open mapping can help.

## Add or update an event (pull request guide)

This page changes only through pull requests on [GitHub](https://github.com/yercizenler/redbook-imagery). Anyone can open one; a maintainer checks it against HOT's sources before merging.

### 1. Check that it qualifies

- [ ] HOT, or a HOT regional hub, has announced it. You can link a HOT wiki page, a Tasking Manager project or a HOT post.
- [ ] For the imagery column: the imagery's license allows the use you describe. Check it with the [Licensing decoder](licensing.md). If you're not sure, leave it out.

### 2. Edit the page

1. Open [`docs/events.md`](https://github.com/yercizenler/redbook-imagery/edit/main/docs/events.md) on GitHub, or click the ✏️ icon at the top of this page. GitHub forks the repository for you.
2. Add a row to **Ongoing HOT activations**, keeping the newest at the top:

    ```markdown
    | Place, hazard | DD Mon YYYY | [Wiki](https://wiki.openstreetmap.org/wiki/...) | `#hashtag` | [Provider](https://...) (CC BY 4.0) |
    ```

    - **HOT activation:** link the wiki page. If there's no wiki page yet, link the Tasking Manager project.
    - **Hashtag:** copy it exactly as HOT gives it.
    - **Open imagery:** the provider and a link to the release, plus the license in brackets. If you haven't checked, write "See the wiki page".
3. When HOT closes an activation, move its row to **Recently closed** with its end date. Keep about the last five there.
4. Update the _Last checked_ date.

### 3. Open the pull request

- **Title:** `events: add <event>`, `events: close <event>` or `events: update <event>`.
- **Description:** paste the HOT link you used as the source, plus the imagery license link if you added imagery.
- Automated tests check the table format, dates, HOT links and hashtags, then build the site. You can run them yourself with `python tests/check_events.py`.
- Pages in other languages fall back to this English page, so you don't need to translate anything.

A maintainer checks it against HOT's sources and merges it. Thank you!

!!! warning "Not legal advice"
    A listing here doesn't mean you may use the imagery for your purpose. Always check the license with the provider. And please don't sue Batu.

## Where to check for new imagery releases

- **Vantor Open Data:** [event catalog (JSON)](https://maxar-opendata.s3.amazonaws.com/events/catalog.json)
- **Planet:** [source.coop/planet/disasterdata](https://source.coop/planet/disasterdata)
- **OpenAerialMap:** [browse imagery](https://imagery.hotosm.org/browse) (also indexes Vantor, Maxar, Planet and NOAA releases)
- **Umbra / Capella:** their AWS open data buckets
- **International Charter:** [activations](https://disasterscharter.org/web/guest/charter-activations)
- **Copernicus EMS:** [rapid mapping activations](https://mapping.emergency.copernicus.eu/activations/)
- **HDX / ReliefWeb:** dataset and map pages per crisis

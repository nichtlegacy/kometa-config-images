<div align="center">

# Kometa Config & Images

**Build Plex collections with Kometa and give them a consistent look.**
<br>
Try two collections in one movie library or explore the full set of rules, posters and overlays.

[![Validation](https://github.com/nichtlegacy/kometa-config-images/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/nichtlegacy/kometa-config-images/actions/workflows/validate.yml)
[![Kometa v2.5.5](https://img.shields.io/badge/Kometa-v2.5.5-345e75)](docs/installation.md)
[![296 collection definitions](https://img.shields.io/badge/Definitions-296-476854)](docs/collections.md)
[![114 posters](https://img.shields.io/badge/Posters-114-d79517)](docs/gallery/README.md)
[![German summaries](https://img.shields.io/badge/Summaries-German-476854)](docs/collections.md)
[![Original work under MIT](https://img.shields.io/badge/Original_work-MIT-yellow.svg)](LICENSE)

[Quick start](#quick-start) • [Collections](#collections) • [Gallery](docs/gallery/README.md) • [PosterOrbit](#posterorbit) • [Overlays](#overlays) • [Kometa Lists](#kometa-lists) • [Tools](#tools-and-workflow) • [Configuration](#configuration-reference)

<a href="docs/gallery/README.md"><img src="docs/gallery/library.jpg" width="900" alt="Twelve collection covers from Plex show movie and TV universes, themes, directors and actors."></a>

<sub>A selection from my Plex library. The gallery includes earlier artwork and the individual poster files available here.</sub>

</div>

## Overview

I use Kometa to organize films and shows around the way I look for something to watch. Some collections follow a public list. Others use the metadata and viewing history already in Plex. The collection descriptions are in German.

The [starter](config/config.example.yml) creates **90 Minute Movies** and **Directorial Debuts**. The [full example](config/config.yml) adds TV shows, anime, documentaries, shared universe templates and optional artwork. Both examples leave personal ratings alone and have no automatic media imports.

## Quick start

Use a test movie library, Docker, a Plex token and a TMDb API key. Start at the repository root in a POSIX shell. Keep the runtime directory outside the checkout. The [starter ZIP](docs/installation.md#starter-archive) uses the same two YAML files.

```bash
RUNTIME="$HOME/kometa-example"
(
  set -eu
  umask 077
  mkdir "$RUNTIME"
  mkdir -p "$RUNTIME/collections/movies"
  cp config/config.example.yml "$RUNTIME/config.yml"
  cp config/collections/movies/starter.yml "$RUNTIME/collections/movies/"
)
```

If the directory already exists, stop and choose a fresh path. Edit `$RUNTIME/config.yml`. Replace `Movies` with the exact library name and set the Plex URL, Plex token and TMDb key. Keep credentials out of the checkout.

> The next command writes collections to Plex. Check for existing collections with the same names first.

```bash
docker run --rm \
  -v "$RUNTIME:/config:rw" \
  kometateam/kometa:v2.5.5 --run --collections-only
```

Look for both names in the run log. Matching films appear in Plex. An empty selection can leave a collection absent.

### Installation

The [installation guide](docs/installation.md) covers container connectivity, the full folder layout, a single-library run, backups and recovery. No extra artwork service is needed to start.

## Collections

| Start with | What you get |
| --- | --- |
| [90 Minute Movies](config/collections/movies/starter.yml) | Up to 100 unwatched 1080p films, randomized per viewer, with a hard 90-minute ceiling and additional genre, year and rating filters. |
| [Directorial Debuts](config/collections/movies/starter.yml) | First features in release order. |
| [Letterboxd Fan Favorites](config/collections/movies/movies-local.yml) | The published list order, limited to titles in your library. |
| [Cannes Golden Palm Winners](config/config.yml) | Palme d'Or winners in one collection. |
| [Movie universes](config/universe.yml) · [TV universes](config/collections/shows/universe_shows.yml) | Separate movie and show selections that share one template. |
| [TV and episode lists](config/show-list.yml) | Sitcoms, adaptations, holiday episodes and a chronological viewing order. |
| [Anime](config/collections/anime/anime-collections.yml) | Studio, era, franchise and AniList selections. |

[Browse all collection modules](docs/collections.md) · [See the Plex screenshots](docs/gallery/README.md#plex-screenshots)

## Posters

<table>
  <tr>
    <td width="25%"><a href="docs/gallery/collections.md"><img src="docs/gallery/thumbs/Collections/Heist-Movies.jpg" alt="The Heist Movies collection cover." width="210"></a></td>
    <td width="25%"><a href="docs/gallery/collections.md"><img src="docs/gallery/thumbs/Collections/Time-Travel.jpg" alt="The Time Travel Movies collection cover." width="210"></a></td>
    <td width="25%"><a href="docs/gallery/universes.md"><img src="docs/gallery/thumbs/Universe/James%20Bond.jpg" alt="The James Bond universe cover." width="210"></a></td>
    <td width="25%"><a href="docs/gallery/universes.md"><img src="docs/gallery/thumbs/Universe/MiddleEarth.jpg" alt="The Middle Earth universe cover." width="210"></a></td>
  </tr>
</table>

[61 collection posters](docs/gallery/collections.md) · [51 universe posters](docs/gallery/universes.md) · [2 personal list posters](docs/gallery/persons.md)

Open a set, then select a thumbnail to view its 2000 × 3000 original. To use one in Plex, follow the [asset naming example](docs/configuration.md#collection-posters). Check [artwork rights](THIRD_PARTY_NOTICES.md) before redistribution.

## PosterOrbit

[![Revenge Movies from the Oldboy artwork through three candidates to the final library cover.](docs/gallery/posterorbit-workflow.jpg)](docs/tools.md#posterorbit)

For Revenge Movies, I picked the lone figure from Oldboy. The doorway draws the eye and the shadow below it leaves room for the collection title.

[![Christopher Nolan from transparent portrait through grayscale framing to a Kometa asset.](docs/gallery/posterorbit-person.jpg)](docs/tools.md#posterorbit)

For actors, directors and writers, I use the same head position and title treatment across the shelf. PosterOrbit exports each result to a folder such as `Christopher Nolan/poster.jpg`. Kometa reads the asset when the collection name and asset settings match.

[Get PosterOrbit](https://github.com/nichtlegacy/posterorbit) · [See the poster workflow](docs/tools.md#posterorbit) · [Place a collection poster](docs/configuration.md#collection-posters)

## Overlays

[![No Other Choice, Project Hail Mary and Across the Spider-Verse show movie badges. Mr. Robot, Breaking Bad and Scrubs show network marks.](docs/gallery/library-overlays.jpg)](docs/gallery/overlays.md)

These are finished posters from my library. Both examples start with overlays disabled. The optional movie recipe adds a gradient, resolution, source format and a recent addition badge. TV shows use network marks. The [gallery notes](docs/gallery/overlays.md) explain which details, including IMAX, differ from the supplied recipe.

[Compare logo variants and screenshots](docs/gallery/overlays.md) · [Enable overlays and protect original artwork](docs/overlays.md)

## Lists and data sources

The starter uses Plex and [TMDb list 8730414](https://www.themoviedb.org/list/8730414). The full example adds [TMDb list 8730415](https://www.themoviedb.org/list/8730415), IMDb, MDBList, AniList and local TVDb episode orders. No Trakt account is required.

[Learn how list sources and ordering work](docs/collections.md#list-sources)

## Kometa Lists

To combine two movie lists, I use **Kometa Lists** separately. If Friday's picks are `11, 12, 13` and Sunday's are `13, 11, 14`, a two-vote minimum keeps **11 and 13** on the first export. Kometa reads the result as a local `text_file`. You can try this without publishing a TMDb list.

[Get Kometa Lists](https://github.com/nichtlegacy/kometa-lists) · [Build Shared Picks from two files](docs/tools.md#kometa-lists) · [Compare list sources](docs/collections.md#list-sources)

## Tools and workflow

I use Kometa Lists for local rankings, Posterizarr for clean artwork, PlexPosterSync for individual sets and PosterOrbit for collection covers. Kometa manages collection membership, descriptions and overlays. Agregarr controls which rows people see on Home and Recommended.

The [tool guide](docs/tools.md) also covers poster and logo synchronization, list building, Kometa skills, Foyer, marquee and MediaWatch.

## Configuration reference

| Task | Guide |
| --- | --- |
| Install the examples or isolate a test library | [Installation](docs/installation.md) |
| Select modules, add posters or schedule full and diff runs | [Configuration](docs/configuration.md) |
| Find the builder behind a collection | [Collection catalog](docs/collections.md) |
| Check YAML and local dependencies without Plex | [Offline validation](docs/troubleshooting.md#offline-validation) |
| Diagnose missing items, bad paths or stale artwork | [Troubleshooting](docs/troubleshooting.md) |

See the [changelog](CHANGELOG.md) for migration notes.

## Credits and license

Thanks to the [Kometa project](https://github.com/Kometa-Team/Kometa), its default configuration authors, the list maintainers and the artists whose work appears in these examples.

[MIT](LICENSE) covers original configuration, documentation and scripts by nichtlegacy. Third-party material has separate terms. See [credits and usage rights](THIRD_PARTY_NOTICES.md).

## Disclaimer

This independent project is unaffiliated with Plex, Kometa and the media companies shown here.

<img src="https://www.themoviedb.org/assets/v4/logos/v2/blue_short-8e7b30f73a4020692ccca9c88bafe5dcb6f8a62a4c6bc55cd9ba82bb2cd95f6c.svg" alt="The Movie Database logo." width="72">

This product uses the TMDB API but is not endorsed or certified by TMDB.

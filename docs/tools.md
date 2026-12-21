# Tools and workflow

[Project overview](../README.md) · [Collection sources](collections.md#list-sources) · [Overlay setup](overlays.md)

The starter needs a Plex movie library, a TMDb API key and [Kometa](https://github.com/Kometa-Team/Kometa). The rest of this page describes how I maintain a larger library. You can use the YAML without running my other tools.

## Artwork

| Tool | What I use it for |
| --- | --- |
| [Posterizarr](https://github.com/fscorrupt/posterizarr) | Prepare clean posters and other artwork before Kometa runs. |
| PlexPosterSync | Choose MediUX or The Poster Database sets in the browser, transfer them to Plex and keep matching files up to date. |
| Poster sync scripts | Synchronize artwork between asset directories and reuse the same files for a title in multiple libraries. |
| Plex Logo Sync | Select an available clear logo for movies and series that have none selected. Leave an existing choice in place. |
| [PosterOrbit](#posterorbit) | Build matching covers from textless art, logos or custom PSD templates. Earlier covers were made by hand in Photoshop. |

These scripts and design templates are separate from this pack. Use clean originals as the input for overlays. If another tool overwrites finished posters, review which application is writing to each path.

## PosterOrbit

[PosterOrbit](https://github.com/nichtlegacy/posterorbit) is a separate Python CLI and agent skill tested on macOS and Linux. Native Windows verification is pending. This configuration pack works on its own. The [two comparisons](../README.md#posterorbit) show examples from a Plex library.

1. For Revenge Movies, I compared Kill Bill, Oldboy and The Revenant at shelf size. The second image keeps the silhouette readable above the title.
2. For people, start with a transparent portrait. Use `posterorbit people config/actors.yml config/directors.yml --photos cutouts --out staging --only "Christopher Nolan"` to check a single name. Remove the filter for the full batch. Supply your own authorized images.
3. Review the 2000 × 3000 JPEGs. Match the exact collection name and [configure local assets](configuration.md#collection-posters) before moving anything into a library. Review existing poster URLs and asset priority first.

Genre uses a text title, Universe a franchise mark and Brand a mark above a separate name. Center places type over softened artwork. Card needs just a logo and a color. Person fits the name above a grayscale portrait. All six render locally.

## Collections and discovery

| Tool | Responsibility |
| --- | --- |
| [Kometa](https://kometa.wiki/) | Evaluate collection rules, write collection descriptions and optionally apply overlays. |
| [Agregarr](https://github.com/bitr8/agregarr) | Choose which existing collections and hubs appear on Home and Recommended, and in what order. |
| Importarr | Optional media import workflow. |

An item can belong to a collection even when its row is hidden from Home. Check the collection in the library before debugging visibility.

## Kometa Lists

[Kometa Lists](https://github.com/nichtlegacy/kometa-lists) is an optional movie list tool. The [Kometa Skill Library](https://github.com/nichtlegacy/kometa-skill) helps me compare sources. For two local lists, I use the following workflow with the CLI installed in its own environment.

In a fresh private directory, create the two inputs and a rule that requires both votes.

```bash
mkdir config exports
echo '{"count": 3, "ids": [11, 12, 13]}' > config/friday.json
echo '{"count": 3, "ids": [13, 11, 14]}' > config/sunday.json
echo '{"mode":"merge","min_lists":2,"sources":[{"file":"friday.json"},{"file":"sunday.json"}]}' > config/picks.json
kometa-lists validate config/picks.json
kometa-lists export config/picks.json -o exports/demo-picks.txt
cat exports/demo-picks.txt
```

The first export contains `tmdb:11` and `tmdb:13` on separate lines, in that order. Merge retains earlier picks on later runs. For a changing ranking, use mirror mode with ordering enabled instead.

Before connecting a library, replace the example IDs and update the counts in both input files. Export to a **new** file so the demo picks cannot carry over. Reserve this file for the real collection.

```bash
kometa-lists export config/picks.json -o exports/picks.txt
cat exports/picks.txt
```

Mount the export **directory** with `-v "$PWD/exports:/lists:ro"` before the Docker image name. The exporter replaces its file atomically and creates it with owner-only permissions. Give Kometa the same numeric user ID and check its access. Put the following in a separate `shared-picks.yml` in your private Kometa runtime.

```yaml
collections:
  Shared Picks:
    text_file: /lists/picks.txt
    sync_mode: sync
    collection_order: custom
```

Add `- file: /config/shared-picks.yml` under the movie library's `collection_files` in your runtime configuration. Review the export first. Sync can remove titles from a collection. Run Kometa only after a successful export. The [two public lists](collections.md#list-sources) used by the examples work independently of this workflow.

For a matching poster, use PosterOrbit with the same title, `Shared Picks`, and export to a staging directory with `--kometa`. Check [asset placement](configuration.md#collection-posters) before moving the folder.

## Sharing a library

- [Foyer](https://github.com/nichtlegacy/foyer) is the open-source version of my Plex welcome guide. It helps guests sign in, set up devices and find answers in a shared wiki.
- [marquee](https://github.com/nichtlegacy/marquee) turns the week's Plex additions into a poster for Discord.
- [MediaWatch](https://github.com/nichtlegacy/MediaWatch) provides a Discord dashboard for Plex or Jellyfin and controls for active streams.

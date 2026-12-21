# Configuration reference

[Install](installation.md) · [Collection catalog](collections.md) · [Overlay recipes](overlays.md)

## Choose a starting point

| File | Libraries | Requirements |
| --- | --- | --- |
| [Starter](../config/config.example.yml) | One movie library | Plex and TMDb |
| [Full example](../config/config.yml) | Movies, TV Shows, Anime, Documentaries | Plex, TMDb, MDBList and public data sources used by the selected files |

The full example treats Anime as a show library and Documentaries as a movie library. Actual Plex library names belong directly under `libraries`. Use the same names in command-line selectors. Remove unused sections instead of leaving empty library names.

## How files fit together

- The main configuration owns credentials, settings and library wiring.
- `collection_files` selects named YAML files or a built-in Kometa default. Never point it at the entire config directory.
- `external_templates` shares the [universe rules](../config/templates/universe.yml) between film and TV definitions. Keys map each universe to a source, optional exclusions, a German description and a sort order.
- `overlay_files` is opt-in. The [recipes](overlays.md) include all required mounts.
- `settings.sync_mode: sync` lets Kometa remove titles from a managed collection when they leave its source. That changes membership, not media files. The examples disable deletion below the minimum and outside schedules. Check for name collisions before running.

There are no automatic media requests, personal rating updates or bulk critic and audience rating writes. Reading a critic rating in a filter does not update it. Removing an old rating operation does not restore existing values or unlock fields that an earlier configuration changed.

## Collection posters

The gallery is organized for browsing. For local artwork, copy only the posters you want into a separate asset root using the exact Plex collection name. For example, from the checkout root in the same shell as the full setup, choose a **new** asset directory.

```bash
ASSETS="$HOME/kometa-example-art"
mkdir "$ASSETS" &&
  mkdir "$ASSETS/Heist Movies" &&
  cp "posters/nichtlegacy/Collections/Heist-Movies.jpg" "$ASSETS/Heist Movies/poster.jpg"
```

Uncomment these lines inside the existing `settings` block in the full example.

```yaml
  asset_directory: /assets
  asset_folders: true
  prioritize_assets: true
```

Kometa 2.5.5 defaults to `prioritize_assets: false`. Setting it to `true` gives matching local artwork priority over a poster URL. Use library settings to limit the scope.

Add `-v "$ASSETS:/assets:ro"` before the image name in the Docker command. Open the collection after the next run to confirm the artwork. For a PNG source, use `poster.png`. Renaming a PNG to JPG does not convert it.

If two libraries need different posters for the same title, give each library a separate asset directory under its own `settings`. Keep your original images outside any folder an artwork automation can overwrite.

## Full and diff runs

Start with a full run. If a separate scheduler launches Kometa several times per day, you can insert this schedule under a single library, alongside `collection_files`.

```yaml
    schedule:
      - schedule: hourly(23-03)
        mode: full
      - schedule: daily
        mode: diff
```

The example chooses a full run in the overnight window and a diff run otherwise. Set the container's `TZ` to the timezone used by your scheduler and keep the same writable `/config` mount. With no cached baseline a diff run may process the entire library.

Diff runs focus on changed items. Plan regular full runs to reconcile changing source lists, review ordering and expire time-based badges. The YAML schedule selects work when Kometa starts. It does not launch a stopped container. To force a complete pass, add `--mode full` to the run command.

## Customize one collection

1. Open a file in the [catalog](collections.md). Copy the definition and any templates it uses into your working configuration.
2. Change the collection name, `summary` and `sort_title` together. The summary is the text Plex displays.
3. For an ordered public list, use `collection_order: custom` with one source. Use `release` for release dates. A smart collection uses `smart_filter.sort_by` instead.
4. Register the file under the intended library and run that library only. Check both inclusion and exclusion with known titles.

Keep existing image paths intact when extending this repository. External clients may load a specific filename, including case, spaces and punctuation.

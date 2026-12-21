# Installation

[Project overview](../README.md) · [Configuration](configuration.md) · [Troubleshooting](troubleshooting.md)

## 1. Prepare a test library

Use a Plex movie library you can safely change. You need Docker, a Plex server URL reachable **from the container**, a Plex token with library management access and a TMDb API key. The commands below use a POSIX shell and [Kometa v2.5.5](https://github.com/Kometa-Team/Kometa/tree/v2.5.5).

The first run writes collections to Plex. Check for existing collections named **90 Minute Movies** or **Directorial Debuts**. If those names are already in use, choose a separate test library or rename both keys and their sort titles in your runtime copy.

## 2. Create a private working directory

Download the [repository](https://github.com/nichtlegacy/kometa-config-images) and open a terminal at its root. Start with a new directory outside the checkout. The commands stop if the destination already exists.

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

Check that both files exist before continuing. If the directory already existed, pick another name or inspect the existing files first. Keep this directory between runs. It holds credentials, logs, the cache and any generated files.

## 3. Connect Plex and TMDb

Edit the new `$RUNTIME/config.yml` with a local text editor.

| Setting | Enter |
| --- | --- |
| `libraries` → `Movies` | Your exact movie library name, including spaces and capitalization. |
| `plex.url` | The reachable server base URL with scheme and port. The placeholder host deliberately cannot resolve. |
| `plex.token` | Your Plex token, quoted as a YAML string. |
| `tmdb.apikey` | Your TMDb API key, quoted as a YAML string. |
| `tmdb.language` | `de` for German provider metadata. This setting does not translate the included summaries. |

Do not put real values in the repository or paste unredacted logs into issues. A container's `localhost` refers to the container itself. If Plex uses a different Docker network, test the route from the network Kometa will use.

## 4. Run only the two starter collections

```bash
docker run --rm \
  -v "$RUNTIME:/config:rw" \
  kometateam/kometa:v2.5.5 --run --collections-only
```

Both definitions should appear in the run log. In Plex, check the following on matching media.

- **90 Minute Movies** shows a randomized selection of up to 100 unwatched 1080p movies from 1980 onward, at most 90 minutes long, with a critic rating of at least 6.0. Horror, musicals and titles containing Pokémon or Pokemon are excluded. Open it as a different viewer to check the watch-state filter.
- **Directorial Debuts** matches items in [TMDb list 8730414](https://www.themoviedb.org/list/8730414) and orders them by release date.

A collection can be absent if no local items match. The flag limits the run to collection files. It still allows Plex writes. No downloads, poster overlays or bulk rating updates are configured here.

## 5. Try the full pack

Create a **second** runtime directory. Copy the full configuration tree so nested templates, episode lists and overlay files resolve. The example uses the default text font. No additional font is required.

```bash
FULL="$HOME/kometa-full-example"
(
  set -eu
  umask 077
  mkdir "$FULL"
  cp -R config/. "$FULL/"
)
```

Edit `$FULL/config.yml`. Remove unused libraries, set the exact remaining Plex names and replace the connection placeholders. Supply an MDBList key for the [modules that use it](collections.md#list-sources), or remove those definitions and the `mdblist` connector. Review the [configuration guide](configuration.md) before enabling the full set.

Keep overlays commented out. Start with one library, replacing `Movies` below if needed.

```bash
docker run --rm \
  -v "$FULL:/config:rw" \
  kometateam/kometa:v2.5.5 --run --collections-only --run-libraries "Movies"
```

Verify membership, order and artwork in that library. Then add modules in small groups. Use [the overlay instructions](overlays.md) separately.

## Starter archive

The starter ZIP contains the two YAML files from step 2, instructions and notices. Extract it to a new directory. From its root, follow step 2, then configure the **runtime copy**. Use the full repository for additional modules, artwork, offline validation and overlays. Never extract an update into an active runtime.

## Updates and rollback

Keep your runtime files separate from the downloaded examples. Compare new modules before copying them into the runtime directory. Retain backups of the previous YAML, Plex database, selected artwork and Kometa's original posters. Reverting YAML alone does not undo Plex writes. To undo a starter run, remove only the two newly created collections from the test library after confirming they were created by that run. Do not select any option that deletes media.

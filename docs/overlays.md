# Overlay recipes

[Visual examples](gallery/overlays.md) · [Configuration](configuration.md) · [Troubleshooting](troubleshooting.md)

Both examples start with overlays disabled. Applying them updates artwork throughout the selected library. Use a test library, back up clean posters and keep Kometa's original-poster backups. Disable competing poster writers while evaluating a stack.

## Movies

Uncomment the movie `overlay_files` block in the [full runtime configuration](../config/config.yml). Each layer has a distinct job.

| Layer | Position and rule |
| --- | --- |
| [Gradient](../config/overlays/jmxd/gradient.yml) | Full poster. Darkens the artwork behind the badges. |
| Kometa `default: resolution` | Upper left. The recipe disables edition badges. |
| [Source quality](../config/overlay-files/overlay_quality_frame.yml) | Upper right. Filename matching gives REMUX priority over TELESYNC and CAM. |
| [Recently added](../config/overlay-files/recently_added.yml) | Bottom center. Marks movies added within 14 days with NEU. |

[Demo](../config/overlay-files/demo_movies.yml) places a DEMO badge on every movie. Use it alone in a sample library. The earlier [format](../config/video_format.yml), [CAM warning](../config/overlay_cam.yml) and [audio flags](../config/overlay_languages_movies.yml) modules remain available. Avoid stacking multiple recipes in the same position.

## Shows, seasons and episodes

Uncomment the show `overlay_files` block. The [network module](../config/overlay-files/network.yml) reads its PNGs from a separate read-only mount. From the repository root, using the `FULL` variable from [installation](installation.md), run the following only after reviewing the stack and backups.

```bash
docker run --rm \
  -v "$FULL:/config:rw" \
  -v "$PWD/overlays/images:/logos:ro" \
  kometateam/kometa:v2.5.5 --run --overlays-only --run-libraries "TV Shows"
```

- **Shows.** The top mark is selected from 19 networks by weight. A [new show](../config/overlay-files/overlay_show_new.yml) gets NEU for 14 days. Otherwise it can show NEUE FOLGEN for seven days after an episode arrives.
- **Seasons.** [New episodes](../config/overlay-files/overlay_season_new.yml) puts one badge at the top. The same file works in an anime show library.
- **Episodes.** Combine the [1920 × 1080 gradient](../config/overlay-files/gradient-episodes.yml) and [seven-day badge](../config/overlay-files/overlay_episode_new.yml). The badge stays at the upper left without a resolution-dependent offset.

For movies, select your movie library and omit the extra logo mount. Keep all layers intended for the same library in one run. Schedule them with `schedule_overlays` on the library if required. A full pass lets old badges expire.

## Asset paths

| Host path | Container path |
| --- | --- |
| Full runtime copy of [config](../config/) | `/config` |
| [Network and streaming images](../overlays/images/) | `/logos` |
| Optional collection poster root | `/assets` |

Network names must match both Plex metadata and the PNG filename. For a plain mark, change `/logos/network/shadow/` to `/logos/network/` and confirm every selected file exists. To add a network, copy a block in `network.yml`, use the exact file stem as the key and choose a weight. Preserve capitalization, spaces, plus signs and punctuation.

The existing [network shadow directory](../overlays/images/network/shadow/) is also used directly by external configurations. Preserve the published paths. The old `plex-meta-manager/` prefix is obsolete.

## Returning to clean artwork

Stop automatic runs first. Verify that clean backups exist and are readable. For a deliberate cleanup, set `remove_overlays: true` on **only the target library**, run its overlay pass and inspect the restored artwork. Remove the cleanup setting and disable the stack before the next scheduled run. Do not leave `reapply_overlays` enabled routinely. If the backups are missing or already contain badges, restore a known clean source before attempting another pass.

# Troubleshooting

[Installation](installation.md) · [Configuration](configuration.md) · [Overlay recovery](overlays.md#returning-to-clean-artwork)

| Symptom | First check |
| --- | --- |
| Kometa cannot connect to Plex | Check the URL from Docker's network, the server port, TLS and token permissions. The placeholder URL is intentionally invalid. |
| Library not found | Compare the name under `libraries` with Plex and the spelling of `--run-libraries`. Check indentation. |
| File or shared template missing | Confirm the mount contains `config.yml` directly at `/config/config.yml`. Copy the nested module, list and template directories too. |
| The 90-minute collection is empty | Check runtime, 1080p resolution, critic rating, year, excluded genres and the viewer's play state. Try a known matching movie in the test library. |
| A collection has unexpected titles | Check the source list and Plex item matching. Verify which library you selected before changing any filters. |
| Ranked list looks alphabetical | Confirm a single source, `collection_order: custom` and Plex's collection sort setting. |
| IMDb returns a provider error | Check the list ID and public access. A provider restriction or deleted list cannot be fixed by changing YAML indentation. Isolate that module and keep other sources enabled. |
| MDBList errors or rate limits | Check the key and quota. Omit dependent modules until the provider is available. |
| Series or episodes do not match | Compare localized Plex titles and the TVDb season and episode numbering with the [local lists](../config/lists/). |
| Network logo missing | Check the `/logos` mount, exact filename, transparency and the show's network value. |
| Double badges or stale NEU | Check original posters and competing artwork tools. Run the entire stack together and schedule a full pass. |
| Collection exists but is absent from Home | Check Plex visibility settings and any separate hub manager, such as Agregarr. |
| Personal ratings look wrong after an older setup | Stop old rating operations. Check a backup and Plex field locks before making changes. These examples do not clear historical ratings. |

## Offline validation

From the repository root with Python 3.10 or later, install PyYAML into an isolated environment and run the checker.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install PyYAML==6.0.3
.venv/bin/python scripts/validate_config.py
```

The checker reads the shipped examples and local assets. It does not open your private runtime directory, contact providers or start Plex. A successful result confirms the checks listed in its output. It does not verify provider availability, library matches, Plex writes or final poster rendering.

If you share a log excerpt, remove tokens, keys, private hostnames, file paths and user information first.

# Collection catalog

[Install](installation.md) · [Browse posters](gallery/README.md) · [Customize a definition](configuration.md#customize-one-collection)

The pack contains 296 named definitions and seven dynamic groups. This counts definitions once per file, even when two libraries share a file. Kometa defaults, titles generated from dynamic groups and the number of matches in Plex are separate counts. The summaries displayed by Plex are in German.

## Four examples

| Collection | Selection | Order |
| --- | --- | --- |
| [90 Minute Movies](../config/collections/movies/starter.yml) | Local Plex filter using the current viewer's play state. The runtime limit includes exactly 90 minutes. | Random, up to 100 |
| [Directorial Debuts](../config/collections/movies/starter.yml) | First features from Emma Tolkin's selection | Release date |
| [Letterboxd Fan Favorites](../config/collections/movies/movies-local.yml) | Films most frequently chosen among Letterboxd members' four favorites | Source rank |
| [Cannes Golden Palm Winners](../config/config.yml) | Kometa's Cannes default, Palme d'Or winners only, annual groups disabled | Release date |

## Movies

| Module | What determines membership |
| --- | --- |
| [Themes and genres](../config/movies-list.yml) | TMDb, IMDb, MDBList and local critic ratings. Includes heists, family movies, time travel, adaptations and the Letterboxd Top 500. |
| [Studio and streaming originals](../config/movies-studios.yml) | Curated TMDb and IMDb selections, with genre and keyword exclusions for originals. |
| [Holidays](../config/movies-holidays.yml) | Five holiday selections. The file does not schedule Home visibility. |
| [Decades](../config/movies-decades.yml) · [Rolling years](../config/collections/movies/movies-best-year.yml) | TMDb lists and IMDb searches. The year group covers the current year and two previous years. Older collections are not automatically deleted. |
| [German streaming charts](../config/collections/movies/movies-recommend.yml) · [Movie charts](../config/collections/movies/charts-movies.yml) | Daily and weekly MDBList selections, TMDb trends and recent films. |
| [Actors](../config/actors.yml) · [Directors and writers](../config/directors.yml) | TMDb person IDs matched to their credits. |
| [Personal lists](../config/persons.yml) | Ranked IMDb lists by BeHaind and BelYves. |
| [IMDb Popular](../config/imdb.yml) · [IMDb Top 250](../config/imdbtop250.yml) · [TMDb](../config/tmdb.yml) | Provider charts, preserving source order. The IMDb modules also handle TV shows. |
| [Oscars](../config/oscars.yml) | IMDb award winners for picture, directing and recent ceremonies. |
| [Universes](../config/universe.yml) | 72 universe keys. Most use a public list. Some combine TMDb collections and individual films, ordered by release. |
| [Resolution](../config/resolution.yml) · [4K Dolby Vision](../config/collections/movies/movies-4k.yml) · [Editions](../config/movies-customresolution.yml) | Plex media details and filename matches for Remux, IMAX and Extended. The documentary example reuses resolution and edition rules. |

## Shows and anime

| Module | What determines membership |
| --- | --- |
| [Shows and episodes](../config/show-list.yml) | TMDb and IMDb lists, Plex searches, per-series ratings and local episode orders. Review localized show and season titles before use. |
| [Show charts](../config/collections/shows/charts-shows.yml) · [TMDb series](../config/collections/shows/tmdb_shows.yml) | Trending, new, popular, highly rated and airing today. The filtered chart example focuses on English and German originals. |
| [Genres, networks and decades](../config/collections/shows/series_taxonomy.yml) | Smart filters over library metadata. Match genre names to your Plex language in both the include list and summary keys. |
| [TV universes](../config/collections/shows/universe_shows.yml) | 21 universe keys, using the same [builder template](../config/templates/universe.yml) as the movie file. |
| [Anime](../config/collections/anime/anime-collections.yml) | AniList charts, genres and themes, a MyAnimeList selection via MDBList, local studios and eras, and TVDb IDs for franchises. |

The [episode lists](../config/lists/) contain ordered `tvdb_episode:series_season_episode` identifiers for The Clone Wars, Halloween and Christmas. Keep the three files together with the show module. A missing episode in Plex does not change the order of the remaining IDs.

## List sources

- [TMDb 8730414](https://www.themoviedb.org/list/8730414) follows Emma Tolkin's Letterboxd selection of directorial debuts.
- [TMDb 8730415](https://www.themoviedb.org/list/8730415) follows Letterboxd's fan favorites. Keep the single builder and `collection_order: custom` together to preserve the published order.
- IMDb lists use `ls…` identifiers. Access and membership can change independently of this repository. A syntactically valid ID does not guarantee that IMDb will return the list.
- MDBList is used in the theme, holiday, recommendation, movie chart, show chart, anime and movie universe modules. To omit it, remove those modules or remove the affected definitions. For universes, remove each affected key from `data` and the associated variable maps as well.
- AniList and public chart providers may throttle traffic. Begin with the starter if you want to check Plex connectivity without the larger catalog.

The configuration consumes published lists. It does not publish lists, create accounts or manage media downloads.

# Collection catalog

[Library tour](../README.md#collections) · [Install](installation.md) · [Browse posters](gallery/README.md) · [Customize a definition](configuration.md#customize-one-collection)

The pack contains 296 named definitions and seven dynamic groups. This counts definitions once per file, even when two libraries share a file. Kometa defaults, titles generated from dynamic groups and the number of matches in Plex are separate counts. The summaries displayed by Plex are in German.

[Movies](#movies) · [Universes](#universes) · [Formats](#formats-and-documentaries) · [TV](#shows-and-anime) · [Anime](#anime) · [Sources](#list-sources)

## Four examples

| Collection | Selection | Order |
| --- | --- | --- |
| [90 Minute Movies](../config/collections/movies/starter.yml) | Local Plex filter using the current viewer's play state. The runtime limit includes exactly 90 minutes. | Random, up to 100 |
| [Directorial Debuts](../config/collections/movies/starter.yml) | First features from Emma Tolkin's selection | Release date |
| [Letterboxd Fan Favorites](../config/collections/movies/movies-local.yml) | Films most frequently chosen among Letterboxd members' four favorites | Source rank |
| [Cannes Golden Palm Winners](../config/config.yml) | Kometa's Cannes default, Palme d'Or winners only, annual groups disabled | Release date |

## Movies

<a href="../screenshots/movie-lists.png"><img src="../screenshots/movie-lists.png" width="100%" alt="Two shelves of themed collections from the Plex movie library."></a>

The screenshots here are from April 2025. The table links to the current rules. See the [complete list of themes](../README.md#movie-lists) for all 75 names, including *Revenge Movies* and *Y2K Vibes*.

### Themes, studios and holidays

| Module | What determines membership |
| --- | --- |
| [Themes and genres](../config/movies-list.yml) | TMDb, IMDb, MDBList and local critic ratings. Includes heists, family movies, time travel, adaptations and the Letterboxd Top 500. |
| [Studio and streaming originals](../config/movies-studios.yml) | Curated TMDb and IMDb selections, with genre and keyword exclusions for originals. |
| [Holidays](../config/movies-holidays.yml) | Five holiday selections. The file does not schedule Home visibility. |
| [Decades](../config/movies-decades.yml) · [Rolling years](../config/collections/movies/movies-best-year.yml) | TMDb lists and IMDb searches. The year group covers the current year and two previous years. Older collections are not automatically deleted. |

### Charts, awards and critics

<p align="center">
<a href="../posters/nichtlegacy/Collections/95%25%2B%20Rated%20Movies.jpg"><img src="gallery/thumbs/Collections/95%25%2B%20Rated%20Movies.jpg" width="19%" alt="The 95%+ Rated Movies poster."></a>
<a href="../posters/nichtlegacy/Collections/100%25%20Rated%20Movies.jpg"><img src="gallery/thumbs/Collections/100%25%20Rated%20Movies.jpg" width="19%" alt="The 100% Rated Movies poster."></a>
<a href="../posters/nichtlegacy/Collections/Top-Grossing-All-Time.jpg"><img src="gallery/thumbs/Collections/Top-Grossing-All-Time.jpg" width="19%" alt="The Top 50 Grossing Films of All-Time poster."></a>
<a href="../posters/nichtlegacy/Collections/Top-Grossing-Annually.jpg"><img src="gallery/thumbs/Collections/Top-Grossing-Annually.jpg" width="19%" alt="The Top Grossing Films Annually poster."></a>
<a href="../posters/nichtlegacy/Collections/Must-See-Movies.jpg"><img src="gallery/thumbs/Collections/Must-See-Movies.jpg" width="19%" alt="The Movies You Must See Before You Die poster."></a>
</p>

The two percentage shelves read local Plex critic ratings. A score of **9.5** qualifies for the first and **10** for both. The box office shelves and *Movies You Must See Before You Die* use external lists.

| Module | What determines membership |
| --- | --- |
| [Critic scores and box office](../config/movies-list.yml) | Local smart filters and list selections in the theme file. |
| [German streaming charts](../config/collections/movies/movies-recommend.yml) · [Movie charts](../config/collections/movies/charts-movies.yml) | Daily and weekly MDBList selections, TMDb trends and recent films. |
| [IMDb Popular](../config/imdb.yml) · [IMDb Top 250](../config/imdbtop250.yml) · [TMDb](../config/tmdb.yml) | Provider charts, preserving source order. The IMDb modules also handle TV shows. |
| [Oscars](../config/oscars.yml) | IMDb award winners for picture, directing and recent ceremonies. |

### People

<a href="../screenshots/directors.png"><img src="../screenshots/directors.png" width="100%" alt="Director and writer collections with matching portraits."></a>

| Module | What determines membership |
| --- | --- |
| [Actors](../config/actors.yml) · [Directors and writers](../config/directors.yml) | TMDb person IDs matched to their credits. |
| [Personal lists](../config/persons.yml) | Ranked IMDb lists by BeHaind and BelYves. |

[All actors](../README.md#actors) · [Directors and writers](../README.md#directors) · [Portrait workflow](../README.md#posterorbit)

## Universes

<a href="../screenshots/universes.png"><img src="../screenshots/universes.png" width="100%" alt="The Plex universe shelf includes action series, comedy trilogies and horror franchises."></a>

| Library | Rules | Examples |
| --- | --- | --- |
| [Movies](../config/universe.yml) | 72 keys. Lists, TMDb collections and individual films. Selected franchises use release order. | Batman, James Bond, The Matrix, Shrek |
| [TV Shows](../config/collections/shows/universe_shows.yml) | 21 keys. Series follow source order. | Dexter, Arrowverse, Star Trek, The Walking Dead |

Both use the [same template](../config/templates/universe.yml) and need at least two matches. [Explore all 93 entries by library](../README.md#universes) or [browse 51 covers](gallery/universes.md).

## Formats and documentaries

<a href="../screenshots/editions--formats.png"><img src="../screenshots/editions--formats.png" width="100%" alt="Dolby Vision, extended cuts, IMAX and remux collection covers."></a>

The documentary example reuses the movie [resolution](../config/resolution.yml) and [edition](../config/movies-customresolution.yml) rules. Only the movie example adds [4K Dolby Vision](../config/collections/movies/movies-4k.yml). Check your filenames before importing the IMAX, Remux and Extended filters.

## Shows and anime

<a href="../screenshots/tv-show-lists2.png"><img src="../screenshots/tv-show-lists2.png" width="100%" alt="Holiday specials and top episodes from individual series."></a>

[All 28 show and episode lists](../README.md#favorite-episodes) · [The Clone Wars in story order](../README.md#chronological-tv-orders)

| Module | What determines membership |
| --- | --- |
| [Shows and episodes](../config/show-list.yml) | TMDb and IMDb lists, Plex searches, per-series ratings and local episode orders. Review localized show and season titles before use. |
| [Show charts](../config/collections/shows/charts-shows.yml) · [TMDb series](../config/collections/shows/tmdb_shows.yml) | Trending, new, popular, highly rated and airing today. The filtered chart example focuses on English and German originals. |
| [Genres, networks and decades](../config/collections/shows/series_taxonomy.yml) | Smart filters over library metadata. Match genre names to your Plex language in both the include list and summary keys. |

The [episode lists](../config/lists/) contain ordered `tvdb_episode:series_season_episode` identifiers for The Clone Wars, Halloween and Christmas. Keep the three files together with the show module. A missing episode in Plex does not change the order of the remaining IDs.

## Anime

<p align="center">
<a href="../posters/nichtlegacy/Collections/Anime-Movies.jpg"><img src="gallery/thumbs/Collections/Anime-Movies.jpg" width="19%" alt="The Anime Movies poster."></a>
<a href="../posters/nichtlegacy/Universe/Pokemon.jpg"><img src="gallery/thumbs/Universe/Pokemon.jpg" width="19%" alt="The Pokémon Universe poster."></a>
<a href="../posters/nichtlegacy/Collections/Based-on-Comics.jpg"><img src="gallery/thumbs/Collections/Based-on-Comics.jpg" width="19%" alt="The Based on Comics Movies poster."></a>
<a href="../posters/nichtlegacy/Collections/Animation-Movies.jpg"><img src="gallery/thumbs/Collections/Animation-Movies.jpg" width="19%" alt="The Animated Movies poster."></a>
<a href="../posters/nichtlegacy/Collections/Fantasy-Movies.jpg"><img src="gallery/thumbs/Collections/Fantasy-Movies.jpg" width="19%" alt="The Fantasy Movies poster."></a>
</p>

The posters above are from the movie library, where anime appears alongside other animation and adaptations. For series, start with the [58 anime collections](../README.md#anime). The [anime module](../config/collections/anime/anime-collections.yml) offers four ways to pick a series.

| Browse by | Selection |
| --- | --- |
| Charts and new episodes | AniList, MyAnimeList via MDBList and local episode air dates |
| Theme and genre | AniList tags, genres and searches, including Mecha and Short & Bingeable |
| Studio and era | Plex studio and release year filters |
| Franchise | TVDb series IDs, at least two matches, in release order |

## List sources

- [TMDb 8730414](https://www.themoviedb.org/list/8730414) follows Emma Tolkin's Letterboxd selection of directorial debuts.
- [TMDb 8730415](https://www.themoviedb.org/list/8730415) follows Letterboxd's fan favorites. Keep the single builder and `collection_order: custom` together to preserve the published order.
- IMDb lists use `ls…` identifiers. Access and membership can change independently of this repository. A syntactically valid ID does not guarantee that IMDb will return the list.
- MDBList is used in the theme, holiday, recommendation, movie chart, show chart, anime and movie universe modules. To omit it, remove those modules or remove the affected definitions. For universes, remove each affected key from `data` and the associated variable maps as well.
- AniList and public chart providers may throttle traffic. Begin with the starter if you want to check Plex connectivity without the larger catalog.

The configuration consumes published lists. It does not publish lists, create accounts or manage media downloads.

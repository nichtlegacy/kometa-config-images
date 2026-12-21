"""Build only the two-collection starter from an unmodified example checkout."""

import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
FILES = ("config/config.example.yml", "config/collections/movies/starter.yml", "LICENSE")
README = """Kometa Config & Images 2.0.0

This starter creates 90 Minute Movies and Directorial Debuts. Use a test library.
Follow the setup and rollback guide before starting the container.
https://github.com/nichtlegacy/kometa-config-images/blob/main/docs/installation.md

In a POSIX shell at the extracted root, prepare a NEW private runtime.
Stop if the directory already exists.

RUNTIME="$HOME/kometa-example"
(
  set -eu
  umask 077
  mkdir "$RUNTIME"
  mkdir -p "$RUNTIME/collections/movies"
  cp config/config.example.yml "$RUNTIME/config.yml"
  cp config/collections/movies/starter.yml "$RUNTIME/collections/movies/"
)

Edit the runtime config.yml. Set the exact library name, reachable Plex URL,
Plex token and TMDb API key. Keep secrets out of the source directory.
Check for collections with the same names. The next command writes to Plex.

docker run --rm -v "$RUNTIME:/config:rw" kometateam/kometa:v2.5.5 --run --collections-only

Look for both names in the log. A collection needs matching items to appear.
"""


CREDITS = """# Starter credits

Directorial Debuts draws on Emma Tolkin's selection on Letterboxd via
[TMDB list 8730414](https://www.themoviedb.org/list/8730414).
The MIT grant covers original project files only. Follow provider terms.

This product uses the TMDB API but is not endorsed or certified by TMDB.
This independent project is unaffiliated with Plex or Kometa.

"""


def main():
    subprocess.run([sys.executable, ROOT / "scripts/validate_config.py"], check=True)
    target = ROOT / "dist/kometa-config-images-2.0.0-starter.zip"
    if target.parent.is_symlink() or target.is_symlink():
        raise ValueError("Expected a local release directory and file")
    target.parent.mkdir(exist_ok=True)
    contents = {name: (ROOT / name).read_bytes() for name in FILES}
    contents["README.txt"] = README.encode()
    contents["THIRD_PARTY_NOTICES.md"] = CREDITS.encode()
    with TemporaryDirectory(dir=target.parent) as temp:
        staged = Path(temp) / target.name
        with ZipFile(staged, "w") as archive:
            for name, data in contents.items():
                archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
        with ZipFile(staged) as archive:
            if archive.testzip() or set(archive.namelist()) != set(contents):
                raise ValueError("Invalid starter archive")
        staged.replace(target)
    print(target.name)


if __name__ == "__main__":
    main()

# playlist-fixer

Fix your Spotify playlists with code instead of swapping songs by hand. Replaces re-recorded tracks (like Taylor's Version) with the original recordings, keeping every song's position.

> The story behind this project, including the mistakes I made along the way: [I Got Tired of Swapping Taylor's Version Songs by Hand](https://quietbytes.hashnode.dev/replace-taylors-version-with-originals-spotify-playlists-python)

## Features

- Keeps every song in its exact position
- Previews changes by default, and only writes when you turn that off
- Leaves a track as it is when no original exists (for example "From the Vault" songs)
- Refuses to write a playlist that contains local files or unavailable tracks, so nothing is lost silently

## Tech stack

- Python 3.9+
- [Spotify Web API](https://developer.spotify.com/documentation/web-api) via [spotipy](https://spotipy.readthedocs.io/)
- [python-dotenv](https://github.com/theskumar/python-dotenv) for loading secrets from `.env`

## Prerequisites

- A **Spotify Premium** account (Spotify requires the owner of a Development Mode app to have Premium)
- A free Spotify developer app (see step 2 below)

## Installation

**1. Clone and install**

```bash
git clone https://github.com/Snitch-1302/playlist-fixer.git
cd playlist-fixer
pip install -r requirements.txt
```

**2. Create a Spotify developer app**

1. Open the [Developer Dashboard](https://developer.spotify.com/dashboard) and click **Create app**.
2. Enter any name and description.
3. Redirect URI: `http://127.0.0.1:8888/callback`, then click **Add** (it must be `127.0.0.1`, not `localhost`).
4. Tick **Web API**, accept the terms and save.
5. In the app's **Settings**, copy the Client ID and Client secret.

**3. Add your credentials**

```bash
cp .env.example .env      # Windows PowerShell: copy .env.example .env
```

Fill in `.env`. It's listed in `.gitignore`. Never commit or share it.

## Usage

The script overwrites the playlist, so duplicate it first (select all songs, then add them to a new playlist).

1. Open `swap.py` and set `PLAYLIST_ID` to your playlist's share link or ID.
2. Run a preview. By default it changes nothing:

   ```bash
   python swap.py
   ```

3. Check that the swaps are right, that Old count and New count are equal, and that the "kept" list only contains tracks with no original.
4. Set `DRY_RUN = False` in `swap.py` and run it again.

The first run opens a browser to authorize the app. If the page afterwards looks like an error, that's normal.

## Configuration

The settings at the top of `swap.py`:

| Setting | Meaning |
|---|---|
| `PLAYLIST_ID` | Playlist share link or 22-character ID |
| `ARTIST` | Artist to search for (default `Taylor Swift`) |
| `TAG` | Label that marks a re-recording, written in brackets in titles (default `Taylor's Version`) |
| `DRY_RUN` | `True` previews only, `False` changes the playlist |

Change `ARTIST` and `TAG` to fix another artist's re-recordings. Labels in other styles (like `Song - 2011 Remaster`) need a change to the `TV` pattern in the script.

## How it works

1. Reads the playlist in order.
2. For each track whose album contains the tag, searches for the same title on the original album.
3. Accepts a result only if the title matches exactly (ignoring punctuation and case) and the album isn't a re-recording.
4. Keeps the re-recorded track if no original exists.
5. Writes the whole list back in order, 100 tracks per request.

## Limitations

- "Date added" resets for every song, because the playlist is rewritten.
- Playlists with local files or unavailable tracks are not written.
- Only playlists you own or collaborate on can be read.
- Spotify's API changes often. See the [Spotify developer blog](https://developer.spotify.com/blog/2026-02-06-update-on-developer-access-and-platform-security) if something breaks.

## Troubleshooting

| Problem | Fix |
|---|---|
| `No client_id. Pass it or set a SPOTIPY_CLIENT_ID environment variable` | Create `.env` from `.env.example` and fill it in. |
| `INVALID_CLIENT: Invalid redirect URI` | The redirect URI in the dashboard must match `SPOTIPY_REDIRECT_URI` exactly. |
| `Unsupported URL / URI` | `PLAYLIST_ID` is wrong. Use the full share link or the 22-character ID, with nothing extra. |
| `403` error | The app owner needs Premium, and the playlist must be yours. |
| Login stuck or expired | Delete the `.cache` file and run again. |

When you're finished, delete the app in the dashboard and remove its access at [spotify.com/account/apps](https://www.spotify.com/account/apps).

## Disclaimer

Unofficial fan project, not affiliated with Spotify or any artist. It only reorders playlists in your own account. Use at your own risk and keep backups.

## License

[MIT](LICENSE)

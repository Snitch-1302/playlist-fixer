# playlist-fixer

Fix your Spotify playlists with code instead of swapping songs by hand. Replaces re-recorded tracks (like Taylor's Version) with the original recordings, **keeping every song in its exact position**.

I wrote this because I was too tired to manually swap Taylor's Version songs for the originals across dozens of playlists. Spotify has no "swap version" button, and adding the original puts it at the bottom of the playlist. This script reads a playlist in order, swaps each re-recorded track for its original, and writes the full list back, so your ordering is preserved.

It's a short, single script on purpose. Read it, change it, and make it fix whatever your playlists need.

Full walkthrough, including the mistakes along the way: [I Got Tired of Swapping Taylor's Version Songs by Hand](https://quietbytes.hashnode.dev/replace-taylors-version-with-originals-spotify-playlists-python)

## Requirements

- Python 3.9+
- A **Spotify Premium** account (Spotify requires the owner of a Development Mode app to have Premium)
- A free Spotify developer app (see below)

## Setup

**1. Install**

```bash
git clone https://github.com/Snitch-1302/playlist-fixer.git
cd playlist-fixer
pip install -r requirements.txt
```

**2. Create a Spotify developer app**

1. Open the [Developer Dashboard](https://developer.spotify.com/dashboard) and click **Create app**.
2. Enter any name and description.
3. Redirect URI: `http://127.0.0.1:8888/callback`, then click **Add**. (It must be `127.0.0.1`, not `localhost`.)
4. Tick **Web API**, accept the terms and save.
5. In the app's **Settings**, copy the Client ID and Client secret.

**3. Add your credentials**

```bash
cp .env.example .env      # Windows PowerShell: copy .env.example .env
```

Fill in `.env`. It's in `.gitignore`, so it won't be committed. Never share it.

## Usage

Back up your playlist first (select all songs, then add them to a new playlist), because the script overwrites the playlist.

1. Open `swap.py` and set `PLAYLIST_ID` at the top to your playlist's share link or ID.
2. Run it. By default it only previews and changes nothing:

```bash
python swap.py
```

3. Check the output:
   - The swaps are the right songs.
   - Old count and new count are equal.
   - The "kept" list contains only tracks that have no original (like "From the Vault" songs).
4. When it looks right, set `DRY_RUN = False` in `swap.py` and run it again.

The first run opens a browser to authorize the app. If the page afterwards looks like an error, that's normal.

## Make it your own

The settings at the top of `swap.py` are meant to be edited:

```python
PLAYLIST_ID = ""            # playlist link or ID
ARTIST = "Taylor Swift"
TAG = "Taylor's Version"    # label that marks a re-recording
DRY_RUN = True              # True = only preview, False = change the playlist
```

Change `ARTIST` and `TAG` to fix another artist's re-recordings. The tag must be written in brackets in the titles, like `Song (Some Label)`. For other styles (like `Song - 2011 Remaster`), change the `TV` pattern in the script. You can also change the matching rules in step 2 to fit your own playlist problem.

## How it works

1. Reads the playlist in order.
2. For each track whose album contains the tag, searches for the same title on the original album.
3. Accepts a result only if the title matches exactly (ignoring punctuation and case, which rejects things like "Bad Blood - Commentary") and the album isn't a re-recording.
4. Keeps the re-recorded track if no original exists.
5. Writes the whole list back in order, 100 tracks per request.

## Limitations

- "Date added" resets for every song, because the playlist is rewritten.
- Playlists with local files or unavailable tracks are not written (the API can't write them back), so nothing gets lost silently.
- Only playlists you own or collaborate on can be read.
- Spotify's API keeps changing. Development Mode was restricted in 2026 (Premium required, one Client ID per developer, five authorized users, fewer endpoints). See the [Spotify developer blog](https://developer.spotify.com/blog/2026-02-06-update-on-developer-access-and-platform-security) if something breaks.

## Troubleshooting

| Problem | Fix |
|---|---|
| `No client_id. Pass it or set a SPOTIPY_CLIENT_ID environment variable` | Create `.env` from `.env.example` and fill it in. |
| `INVALID_CLIENT: Invalid redirect URI` | The redirect URI in the dashboard must match `SPOTIPY_REDIRECT_URI` exactly. |
| `Unsupported URL / URI` | `PLAYLIST_ID` is wrong. Use the full share link or the 22-character ID, with nothing extra. |
| `403` error | App owner needs Premium; the playlist must be yours. |
| Login stuck or expired | Delete the `.cache` file and run again. |

## Security

Keep your Client secret private and never commit `.env` or `.cache`. When you're done, delete the app in the dashboard and remove access at [spotify.com/account/apps](https://www.spotify.com/account/apps).

## Disclaimer

Unofficial fan project, not affiliated with Spotify or any artist. It only reorders playlists in your own account. Use at your own risk and keep backups.

## License

[MIT](LICENSE)

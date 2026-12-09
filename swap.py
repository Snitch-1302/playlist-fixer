import re
import spotipy
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()   # loads your secrets from the .env file

PLAYLIST_ID = ""            # playlist link or ID
ARTIST = "Taylor Swift"
TAG = "Taylor's Version"    # label that marks a re-recording
DRY_RUN = True              # True = only preview, False = change the playlist

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    scope="playlist-read-private playlist-modify-public playlist-modify-private"))

# matches "(Taylor's Version)" and everything after it, e.g. "(From The Vault)"
TV = re.compile(r"\s*\(" + re.escape(TAG) + r"\).*", re.I)


def norm(s):
    # lowercase and remove punctuation so titles compare fairly
    return re.sub(r"[^a-z0-9 ]", "", s.lower()).strip()


# 1. read the playlist in order
items = []
offset = 0
while True:
    page = sp.playlist_items(PLAYLIST_ID, offset=offset, limit=100)
    items += page["items"]
    if not page["next"]:
        break
    offset += 100

# 2. build the new list in the same order
new_uris = []
kept = []      # re-recordings left in place (no original found)
skipped = 0    # local files / unavailable tracks (can't be written back)

for it in items:
    t = it.get("track") or it.get("item")
    if t is None or t.get("is_local"):
        skipped += 1
        continue
    album = t["album"]["name"]

    # not a re-recording: keep as is
    if TAG.lower() not in album.lower():
        new_uris.append(t["uri"])
        continue

    name = TV.sub("", t["name"]).strip()
    orig_album = TV.sub("", album).strip()
    results = sp.search(
        q=f'track:"{name}" artist:"{ARTIST}" album:"{orig_album}"',
        type="track", limit=10)["tracks"]["items"]

    match = None
    for r in results:
        album_name = r["album"]["name"]
        if not album_name.startswith(orig_album):
            continue
        if TAG.lower() in album_name.lower():
            continue
        if norm(r["name"]) != norm(name):
            continue
        match = r
        break

    if match:
        print(f"{t['name']}  ->  {match['name']}  [{match['album']['name']}]")
        new_uris.append(match["uri"])
    else:
        print(f"NO ORIGINAL FOUND, keeping: {t['name']}")
        kept.append(t["name"])
        new_uris.append(t["uri"])

print(f"\nOld count: {len(items)}   New count: {len(new_uris)}")

print(f"\nKept as {TAG} (no original found):")
if kept:
    for k in kept:
        print("  -", k)
else:
    print("  (none)")

# 3. write back
if DRY_RUN:
    print("\nDRY RUN: nothing was changed. Set DRY_RUN = False to apply.")
elif skipped:
    print(f"\nNot writing: {skipped} local/unavailable track(s) would be lost.")
else:
    sp.playlist_replace_items(PLAYLIST_ID, new_uris[:100])
    for i in range(100, len(new_uris), 100):
        sp.playlist_add_items(PLAYLIST_ID, new_uris[i:i+100])
    print("\nDone.")

# Deleting stale images from Cloudinary

The picture library has 95 retired paths and **92 of them still return HTTP 200**,
including the four wrong queen conch versions Bridge asked to be taken down on
25 October 2026, `regatta-i-spy-20261014` and `glass-window-bridge-20261008-v2`.
The website is safe — pictures.gdsbahamas.com is built from `images.json` and never
links them — but anyone with the raw URL can still download a picture we withdrew.

`delete_conch.py` has been ready to do this since October. It has never run because
it had no credentials.

## Step 1 — get the keys from Cloudinary

Signed in to the account that owns cloud **`icezd9sn`**:

1. Go to **console.cloudinary.com**.
2. Open **Settings → API Keys** (the key also sits on the dashboard).
3. Copy the **API Key** and the **API Secret**. The secret is hidden until you
   click to reveal it.

You need both. The cloud name, `icezd9sn`, is already set and is not a secret.

The account has one pair, the **Root** key created 27 Aug 2026. Root is the master
credential — it can do anything, including deleting the whole library. For a one-off
cleanup it is cleaner to press **Generate New API Key**, name it something like
`cleanup`, use that pair below, and delete it once the run is done; then the Root
secret never leaves the console. Either works — the script does not care which pair
it gets.

## Step 2 — add them as environment variables

The environment **GDS Readers and Activities SM Posting** has Network access set to
**Full**, and with Full access there is no *Network secrets* section to put them in —
that list only appears when access is limited to named hosts. So the route is
environment variables, which is what the settings page offers.

1. Open the environment settings for **GDS Readers and Activities SM Posting**
   (the environment menu on the session → **Edit**).
2. Choose **Environment variables**.
3. Add two, exactly these names:

   | Name | Value |
   |---|---|
   | `CLOUDINARY_API_KEY` | the Cloudinary **API Key** |
   | `CLOUDINARY_API_SECRET` | the Cloudinary **API Secret** |

4. **Save changes.**

Cloudinary also shows a single combined line,
`CLOUDINARY_URL=cloudinary://<api_key>:<api_secret>@icezd9sn`. If that is easier, add
one variable named `CLOUDINARY_URL` with the real key and secret substituted in and
skip the two above — the script reads either form.

Three things to know:

- **A new session is needed.** Environment variables are read when a session's
  container starts. The session that was running while you added them will not see
  them. Start a fresh one and say "run the Cloudinary cleanup".
- **They are stored in plain text.** Anyone who can open that environment's
  settings, or run a command in any session on it, can read them. That is the
  trade-off for this route. `BUFFER_API_KEY`, `OPENAI_API_KEY` and `META_PAGE_TOKEN`
  already live there on the same terms.
- **They can be removed afterwards.** The cleanup is a one-off. Once it has run,
  delete both variables from the same screen; nothing else in the pipeline uses
  them. (Uploads use the unsigned preset, which needs no key.)

Never paste either value into the chat.

## Step 3 — run it

```
python3 delete_conch.py --dry-run                 # the 12 conch paths
python3 delete_conch.py --confirm

python3 delete_conch.py --all-retired --dry-run   # everything retired: 102 paths
python3 delete_conch.py --all-retired --confirm
```

`--dry-run` needs no credentials and is worth reading first: it prints every doomed
path with its current HTTP status, prints every path being KEPT, and refuses to run
at all if a keeper is missing from `images.json`. A 401 or 403 on the first delete
stops the whole run and says no credentials arrived, rather than half-deleting.

`--all-retired` pulls the `retired` array out of `images.json` and adds every path
on it that is not currently referenced by a live image and not on the KEEP list —
90 more than the conch set, 102 in all. Deletion is permanent; Cloudinary has no
undo, and the only copies of some of these are the originals in this container.

## The CDN caches separately

Deleting an asset does not stop `res.cloudinary.com` serving its cached derived
URLs (`<public_id>.png` and the Instagram crops). The purge only happens if
`invalidate=true` rides along with the delete, which the script now sends. It is
asynchronous, and slower than Cloudinary's documentation suggests: on the 1 Dec 2026
sweep of 95 paths, 72 had cleared after 50 minutes, 90 after two hours, and the last
five took just under three. Nothing needs re-running while they drain — the assets
are already gone from storage, which the Admin API confirms immediately.

If a delete has already gone through without it, the only way back is to re-upload
a placeholder to the same public_id with a signed upload and delete it again with
`invalidate=true`. That is what was done for the twelve conch paths on 1 Dec 2026.

## Rotating later

If the key is ever rotated, change both variables on the same screen. Nothing in
the repository holds a copy.

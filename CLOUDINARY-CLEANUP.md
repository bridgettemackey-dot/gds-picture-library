# Deleting stale images from Cloudinary

The picture library has 95 retired paths and **92 of them still return HTTP 200**,
including the four wrong queen conch versions Bridge asked to be taken down on
25 October 2026, `regatta-i-spy-20261014` and `glass-window-bridge-20261008-v2`.
The website is safe — pictures.gdsbahamas.com is built from `images.json` and never
links them — but anyone with the raw URL can still download a picture we withdrew.

`delete_conch.py` has been ready to do this since October. It has never run because
it had no credentials.

## Where the keys are

Cloudinary console, signed in to the account that owns cloud **`icezd9sn`**:

1. Go to **console.cloudinary.com**.
2. The **API Key** and **API Secret** are on the dashboard / **Settings → API Keys**.
   The secret is hidden until you reveal it.
3. You need both. The cloud name is already known and is not a secret.

## How to publish them to this session — two routes

**Route A, preferred: a network secret.** The script now talks to Cloudinary's
Admin API, which authenticates with an ordinary `Authorization` header. This
environment's HTTPS proxy can inject that header from a stored secret, so the key
and secret are never written into an environment variable, never shown on a
settings page, and never pasted into a chat.

In the session's title bar, open the cloud environment menu, choose **Edit**, and
under **Network secrets** (older builds call it **API credentials**) add one for
host **`api.cloudinary.com`**, type **Basic**:

| field | value |
|---|---|
| Username | the Cloudinary **API Key** |
| Password | the Cloudinary **API Secret** |

Claude can also raise that form directly, and will if asked.

**Route B: environment variables.** Same Edit screen, Environment variables:
`CLOUDINARY_API_KEY` and `CLOUDINARY_API_SECRET`. The script uses them if present.
This is simpler but weaker — values sit in plain text on the environment, visible
to anyone who can open its settings or run a command in one of its sessions. Use
Route A unless something forces otherwise.

Either way, a **new session** picks the credentials up; the one that was running
when you added them will not.

## Then

```
python3 delete_conch.py --dry-run     # lists what dies and what is kept
python3 delete_conch.py --confirm     # deletes
```

`--dry-run` needs no credentials and is worth reading first: it prints every
doomed path with its current HTTP status, every path being KEPT, and refuses to
run at all if a keeper is missing from `images.json`. A 401 or 403 on the first
delete stops the run and says no credentials arrived, rather than half-deleting.

The list in the script covers the conch versions. Before confirming, extend
`DOOMED` to the rest of the retired set if the whole sweep is wanted — the full
list of 95 is the `retired` array in `images.json`.

## Rotating later

If the key is ever rotated, delete the stored secret in the same Edit screen and
add the new one. Nothing in the repository holds a copy.

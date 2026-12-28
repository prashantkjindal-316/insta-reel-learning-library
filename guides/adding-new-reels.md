# Add new reels to this library

Any Claude can do this from a fresh copy of the repo. It does not need the Mac, except for the step where the videos are watched.

## 1. Get your chats out of Instagram

The easy way works on your phone. In Instagram open Settings, then Accounts Centre, then Your information and permissions, then Export your information, then Create export. Choose Export to device. Pick only **Messages**, the format **JSON**, and the dates since you last did this. ([Meta calls it Export or Download](https://www.igeeksblog.com/how-to-download-view-your-instagram-data/), depending on your app.) The last reel in here is from 25 December 2026. Instagram sends an email when the file is ready. The menu names move around, so pick the closest match.

Then attach the zip in the Claude chat as it is. Do not put it in this repo. It holds all your chats.

If Claude is open in your Chrome side panel on Instagram, ask it to list the links you sent yourself since the last date above, then paste that list here. If you only have a few, paste the links into a text file. That works too. On the Mac, with Chrome signed in to Instagram, `tools/export_snippet.js` does the same job.

## 2. See what is new

```bash
python3 -I tools/import_chats.py your-file.zip
```

It reads the chat with only you in it. To add one more chat, name it. It takes only the links from that chat, and the name is never saved.

```bash
python3 -I tools/import_chats.py your-file.zip --chat "Full Name"
```

When the list looks right, run it again with `--write` at the end.

We tested this on made up chats, not yet on a real Instagram file. If it says no messages were found, ask Claude to look at the file names inside the zip and fix the script.

## 3. Watch and write notes

On the Mac, `tools/watch_reels.py` downloads each reel, writes down the speech and reads the text on screen. Go slowly, because Instagram blocked us after about 130 quick requests.

Without the Mac, `.tmp/import/to_review.json` has the public caption of each new reel. If you only read the caption, mark the note `caption` so nobody thinks it was watched.

Write one line for each reel and add it with `tools/add_notes.py`. The top of that file shows the shape. Reels that are not about tools, business or work get `skip` and a short reason. New links go through `tools/fetch_new.py`.

## 4. Rebuild and check

```bash
python3 -I tools/build_library.py
```

```bash
python3 -I tools/build_skill_reference.py skills/saved-learnings/references
```

```bash
python3 -I tools/build_plugin.py
```

```bash
python3 tools/tests/test_guides.py
```

```bash
python3 tools/tests/test_plugin.py
```

If a new reel changes the advice in a guide, change the guide. If it only repeats what is there, leave it alone. That is what keeps these files short.

## 5. Before you push

This repo is public. No friends' names, no chat text, no emails, no phone numbers, no keys, nothing about his career. Look at every changed line. Then open a pull request and ask Prashant before you merge.

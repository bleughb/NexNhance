# Nexhance: instructions for an AI agent

Nexhance is the front door to NexClash, a toolkit that removes colour clash from ZX Spectrum games for the
Spectrum Next. This folder holds no toolkit and no game files. Your job here is short: tell the user what will
happen, fetch one pinned NexClash release after their yes, then follow NexClash's own instructions.

## Rules that bind from the first moment
1. Ask first. Never download, install, build, create an account, fork, push, open a pull request or issue,
   upload, or attach a file to an online service without the user's clear yes to that exact thing.
2. You prepare, the user sends. Sending files to the maintainers is the user's own action.
3. Game files (snapshot, recording, tape, disk) never go into this folder, the NexClash folder, a pull request
   or an issue.
4. Use one Python for everything: the first of `python`, `python3`, `py -3` that reports 3.10 or newer.
5. Give commands one per line. Do not join them with `&&`.
6. Record nothing about the user in any file that is handed back.

## Steps
1. Say the text of `FIRST_MESSAGE.md` to the user, in their language, complete. Wait for a yes.
2. Run `python bootstrap.py`. It downloads nothing: it prints what would be fetched (name, version, licence,
   source, size, SHA-256) and where it would go. Show that to the user and ask "shall I download it, or will you?"
3. Only after a yes: `python bootstrap.py --yes`. It checks the size and SHA-256 against `PIN.json`, unpacks,
   and prints the NexClash folder. If it refuses, stop and show the user its message. Do not work around it.
4. Open `AGENTS.md` in the NexClash folder it printed and follow it. From there NexClash's instructions are the
   only ones: its dependency check (a second yes, item by item), its stage runner, its hand-in.
5. Keep each game's work in its own folder beside the toolkit (the bootstrap prints the place), never inside it.

## Which stages can you do?
Read `QUALIFY.md` once NexClash is unpacked. If you fail a tier's task, or fail a stage's exit test twice: stop,
write the state to `RESUME.md` in the game's work folder, and tell the user which tier the next stage needs.
Never claim a higher tier to keep going.

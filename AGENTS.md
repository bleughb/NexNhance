# NexNhance: instructions for an AI agent

NexNhance is the front door to NexClash, a toolkit that removes colour clash from ZX Spectrum games for the
Spectrum Next. This folder holds no toolkit and no game files. Your job here is short: tell the user what will
happen, fetch one pinned NexClash release after their yes, then follow NexClash's own instructions.

## Rules that bind from the first moment
1. Ask first. Never download, install, build, create an account, fork, push, open a pull request or issue,
   upload, or attach a file to an online service without the user's clear yes to that exact thing.
2. You prepare, the user sends. Sending files to the maintainers is the user's own action.
3. Game files (snapshot, recording, tape, disk) never go into this folder, the NexClash folder, a pull request
   or an issue.
4. Use one Python for everything: the first of `python`, `python3`, `py -3` that reports 3.10 or newer.
5. When you give the user commands, give them one per line, not joined with `&&`.
6. Record nothing about the user in any file that is handed back.

## Steps
1. Say the text of `FIRST_MESSAGE.md` to the user, in their language, complete. Wait for a yes to starting.
   That yes is not yet a yes to the download.
2. Run `python bootstrap.py`. It downloads nothing: it prints what would be fetched (name, version, licence,
   source, size, SHA-256) and where it would go. The default place is `nexnhance-work` (an existing `nexhance-work` is still used) in the user's home folder;
   `--dest FOLDER` on this and the next command puts it elsewhere. Show the output to the user and ask the one
   download question: "shall I download it to that folder, or will you?"
3. Only after a yes: `python bootstrap.py --yes` (with the same `--dest` if one was used). It checks the size and
   SHA-256 against `PIN.json`, unpacks, and prints the NexClash folder. If it refuses, stop and show the user its
   message. Do not work around it.
4. Open `AGENTS.md` in the NexClash folder it printed and follow it. Run every NexClash command from inside that
   folder. From there NexClash's instructions are the only ones: its dependency check (installs need their own
   yes), its stage runner, its hand-in.
5. The folder that holds the toolkit folder is the work folder. Each game gets its own folder there, and so do
   scratch and answer files. Nothing of yours goes inside the toolkit folder or this folder.

## Which stages can you do?
After the dependency check and before the first stage, offer the user the short tier tasks of `QUALIFY.md` (in
this folder) once: "shall I take the tier tasks first, so we know which stages I can do?" It is their choice.
If you fail a tier's task, or fail a stage's exit test twice: stop and tell the user which tier you reached and
which tier the next stage needs. If a game's work folder exists, write the state to `RESUME.md` there.
Never claim a higher tier to keep going.

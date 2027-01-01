AI agent: open `AGENTS.md` and follow it.

# NexNhance

If you want ready made patches, A fantastic installer and user interface that works over multiple platforms, see [NXC](https://github.com/jattree/nxc/tree/main )

IF you want to make your own patches, or alter colours, you're in the right place....

The front door to [NexClash](https://github.com/bleughb/nexclash): a toolkit that removes colour clash from
ZX Spectrum games so they play in full colour on the Spectrum Next. NexNhance lets you do a conversion with the
AI assistant you already use. It holds no toolkit code and no game files: it pins one NexClash release, fetches
it safely, and hands over to NexClash's own instructions.

## What you need
- Python 3.10 or newer, and an AI assistant that can read files and run commands on your computer.
- Your own copy of the game: best a snapshot (`.z80`), and, if you can, a recording (`.rzx`) of you playing it. An
  emulator that records RZX makes both. A tape works too, and many disk images: NexClash makes the start snapshot from them
  (copy-protected disks are refused). Without a recording the toolkit plays the game itself, which is weaker evidence.
- Time. An easy game is a few sessions; a hard one is many, and uses a lot of tokens. Nobody has yet measured
  the cost per stage for a range of assistants.

## Start
1. Download or clone this repository.
2. Start your assistant in this folder (not inside the NexClash folder).
3. Tell it: "Open AGENTS.md and follow it."

It will tell you what it is about to do and ask before every download, install and upload.

## Without an assistant
1. `python bootstrap.py` shows what would be downloaded; `python bootstrap.py --yes` downloads and checks it.
2. In the folder it prints, read `README.md`, then `docs/GUIDE.md`. `python nexclash.py patch MyGame.z80` patches a game NexClash
   already supports.
3. To add a new game by hand, follow `CONTRIBUTING.md` there.

## Speed
Some converted games run slower than the original. Each build carries a speed tag: "full speed", "runs at 0.98 of
the original's speed" (with its own figure), or "speed not measured". Your assistant tells you before building. A game
below 1.00 is not refused; making it faster is welcome work. NexClash's `STATUS.md` lists the tag per game.

## Games and software
- [Which games are supported](https://github.com/bleughb/nexclash/blob/main/GAMES.md)
- [All the software you need, or may want](https://github.com/bleughb/nexclash/blob/main/docs/SOFTWARE.md)

## Trying it without a Next
No emulator is required to make the patch. To see it run on your computer, add `--nex` to the `patch` command and use
OverSpec (`run_overspec.bat`, `tools/playtest.py` in the NexClash folder) or CSpect (`run_cspect.bat`). Install the
emulator yourself; neither is bundled.

## Which assistant?
See `QUALIFY.md`. Simple stages need less capable (cheaper) assistants than the building stages, and NexClash has
a short test for each.

## What works where
- Linux x86-64: everything NexClash needs is bundled or built from bundled sources.
- Windows: the assembler is fetched from its own project's release after your yes, checked by SHA-256.
- macOS and ARM Linux: the assembler is built from source after your yes (git, make, a C++ compiler). Nobody has
  yet run the building stages there.
- The release zip itself is tried on fresh Ubuntu, Windows and macOS machines at every release. A full new-game
  conversion started from this front door by an outside assistant has not been done yet.

## Sending your work
NexClash prepares two zip files and tells you where they go. You send them yourself. Your assistant asks for your
consent before your game files are uploaded. Game files never go in a pull request or issue.

## Shared ingredients
What NXC shares between machines (game IDs, cheats by name, credits, art, palettes, fonts, text, music) is in
`jattree/nxc-common`, private: ask Jon (`jattree`) for access. A conversion does not need it. NexClash's pointer and
rules: [docs/formats/NXC_COMMON.md](https://github.com/bleughb/nexclash/blob/main/docs/formats/NXC_COMMON.md).

## Third-party software
NexClash stands on other people's work. With thanks to each:

| Software | By | Licence | Used for |
|---|---|---|---|
| [Python](https://www.python.org/) | Python Software Foundation | PSF-2.0 | runs everything |
| [SkoolKit](https://skoolkit.ca) | Richard Dymond | GPL-3.0-or-later | snapshots, ROM, Z80 emulation |
| [Pillow](https://github.com/python-pillow/Pillow) | Jeffrey 'Alex' Clark and contributors | MIT-CMU | colour sheets, previews |
| [NumPy](https://github.com/numpy/numpy) | NumPy Developers | BSD-3-Clause | some games' builds and checks |
| [jsonschema](https://github.com/python-jsonschema/jsonschema) | Julian Berman | MIT | checks the contributor recipe file |
| [filelock](https://github.com/tox-dev/filelock) | Bernat Gabor (tox-dev) | MIT | one writer at a time for shared files |
| [NXC](https://github.com/jattree/nxc) | Jon Attree | GPL-3.0 | the `.nxc` patch format, packager and loader |
| [ZX0](https://github.com/einar-saukas/ZX0) | Einar Saukas | BSD-3-Clause | compression inside the `.nxc` patch |
| [sjasmplus](https://github.com/z00m128/sjasmplus) | z00m128 and contributors | BSD-3-Clause | assembles the Z80N hook code |
| [Git](https://git-scm.com/) | The Git project | GPL-2.0-only | contribution flow (maintainers) |
| [GitHub CLI](https://cli.github.com/) | GitHub | MIT | pull requests (maintainers) |
| [Ruff](https://github.com/astral-sh/ruff) | Astral Software Inc. | MIT | code checks (maintainers) |
| [PyPy](https://www.pypy.org/) | The PyPy Team | MIT | optional: faster survey runs |
| [Fuse](https://fuse-emulator.sourceforge.net/) | Philip Kendall and the Fuse team | GPL-2.0-or-later | optional: recording a playthrough |
| OverSpec | Jon Attree | its own terms | optional: emulating and trying a game or a build |
| [CSpect](https://mdf200.itch.io/cspect) | Mike Dailly | freeware | optional: trying a build before hardware |
| [MAME](https://www.mamedev.org/) | The MAME Development Team | GPL-2.0 | optional: trying a build |
| [JNext](https://github.com/jorgegv/jnext) | Jorge Gonzalez Villalonga | GPL-3.0 | optional: play-through checks of a build |
| [Ghostscript and GhostPCL](https://ghostscript.com/) | Artifex Software, Inc. | AGPL-3.0 or commercial | optional: rendering printer output |

A C compiler (such as [GCC](https://gcc.gnu.org/) or [Clang](https://clang.llvm.org/)) builds ZX0 once. Only the NXC
packager, ZX0 and sjasmplus are bundled with NexClash; the rest you install yourself. The exact versions and licence
texts are in NexClash: `docs/DEPENDENCIES.md` and `THIRD-PARTY-NOTICES`. None of it is in this repository.

## For maintainers: a contribution arrived
Someone sent you their zips? Follow NexClash's one checklist:
[docs/MAINTAIN.md "A contribution arrived"](https://github.com/bleughb/nexclash/blob/main/docs/MAINTAIN.md#a-contribution-arrived).

## For maintainers: moving the pin
1. Publish the NexClash release; its workflow attaches the zip and `…zip.checksum.json`.
2. Copy version, tag, commit, url, bytes and sha256 from that file into `PIN.json`.
3. Pin gate, in a clean folder: `python bootstrap.py --yes --dest SOMEWHERE`, then there
   `python tools/depcheck.py --selfcheck`, `python tools/runner.py --selfcheck`, `python tools/tiercheck.py --selfcheck`.
4. Commit `PIN.json`. Only the current pin is supported.

Licence: GPL-3.0-or-later. See `NOTICE.md`.

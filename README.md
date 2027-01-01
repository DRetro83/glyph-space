# Glyph Space

See what takes the room on your drive, as blocks: the bigger the block, the more room it takes. For Linux, in one file.
Part of [Glyph](https://github.com/DRetro83/glyph), where it is built in, but it also runs on its own. *Nederlands: zie onderaan.*

> **Test version.** What you remove goes to the trash first, but look well at what you tick.

![Glyph Space](docs/screenshot.png)

## Start it

Download `Glyph-Space.sh` from [Releases](https://github.com/DRetro83/glyph-space/releases) and run `sh Glyph-Space.sh`, or `sh Glyph-Space.sh FOLDER`.

It needs Python 3 and GTK 3, which most Linux desktops have. If not, on Debian: `sudo apt install python3-gi gir1.2-gtk-3.0 python3-gi-cairo`. In Glyph you find it in Start, so you don't need this file there. There is no Windows version.

## What it does

- **Blocks** for your Home, the system and every drive. Click a block to see what it is, click a folder again to go in, Backspace goes up. The colours are kinds of files; click one to light it up.
- **Search** (Ctrl+F): words, `.iso`, `>1gb`, `<500mb`. Only what you look for is left as blocks.
- **Clean-up tips:** caches, half and old downloads, installation ISOs. Nothing is ticked for you.
- **What has grown?** compares with an earlier count. The counts stay on your own pc, in `~/.local/state/glyph/space`.
- **Not touched for long:** big files that did not change for 6 months, 1 or 2 years.
- **Find duplicates:** compares the whole content. You choose which copy stays.
- **Disks:** every disk with its partitions and free room, how healthy it is, and how fast it reads. Only to look at.
- **Programs**, by size: games from Steam, Heroic, Lutris and Faugus, Flatpak apps and Debian programs.
- **Clean the system:** update files, packages nothing uses, the old system log and unused Flatpak parts. It asks first, then your password.
- **Compare two folders:** is everything of one also in the other? Then one can go to the trash.
- **Move** to another place or drive (copied and compared first), or to the **trash**, with Undo. You can look through the trash, put things back and empty it.

In the blocks, the system and the settings of your programs can be looked at, not removed. Only emptying the trash, *Delete for good* in the trash and *Clean the system* are final, and all three ask first.

![Clean-up tips](docs/tips.png)

## Build it

`./build.py` makes `out/Glyph-Space.sh`. `tests/run.sh` tests it in a Home of its own (needs `xvfb`).
The code lives here; `./to-glyph.py ../glyph` puts the same version in Glyph.

---

## Nederlands

Zie met blokken wat er plaats inneemt op je schijf. Download `Glyph-Space.sh` bij [Releases](https://github.com/DRetro83/glyph-space/releases) en start het met `sh Glyph-Space.sh`. In Glyph zit het al ingebouwd: kijk in Start bij **Ruimte**.

Je kan zoeken, dubbele bestanden vinden, opruimtips bekijken, zien wat er gegroeid is en wat je lang niet aangeraakt hebt. Wat je weg doet, gaat eerst naar de prullenbak. Alleen voor Linux.

## Licence

GPL-3.0, like Glyph. See [LICENSE](LICENSE).

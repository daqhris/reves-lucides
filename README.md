# Rêves lucides · operator console

Digital companion of the play *Rêves lucides d'une santé sans-papiers* (one repo, two pages): `stage/` for the onstage laptop, `console/` for the far laptop.
Offline operator console for the far laptop of *Rêves lucides d'une santé sans-papiers*
(Kaaistudios, Brussels, 9 December 2026). One file, no dependencies, no network, no accounts.

## Use (Windows, show laptop)
1. Copy the two films into `media\films\` and the street sounds (WAV) into `media\sounds\`.
2. Double-click `tools\make-manifest.bat`. It lists the files for the console (`media\manifest.js`, not committed).
3. Open `console\index.html` in Chrome or Edge from the folder (not from the website).
4. Media panel: each slot picks a file from the lists (films in name order, sounds in name order by default). Check the durations shown (film 1 is 10:14, film 2 is 10:34; a warning shows otherwise) and use ▶ to listen to a sound before assigning it. The choice is remembered on that laptop. The badge turns green at 8/8 (2 films, 6 street sounds; the jackpot sound is optional). "Choose file" still works for a file outside the folder.
5. Press **Start show clock** (planned 20:30) or **Rehearsal: start now**.
6. Press **GO** (Space) each time the stage cue happens. Films end on black; each bedtime starts its own street sound; the jackpot (J) is pressed by hand.
7. Red CUT MARK warnings appear 90 s before 21:19 and 22:08 (planned time plus live drift).

Keys: Space GO · ← back · B black (press twice) · F fullscreen · J jackpot (press twice) · X clear overlay · A street sound on/off · D fade out · Esc leave stage view.

The whole folder, media included, can be copied to a USB stick and run from another computer the same way (re-run `tools\make-manifest.bat` there if file names change).

## Edit the run of show
The cue list is the `CUES` array at the top of the script in `index.html`
(minutes from 20:30, mirroring the working structure document).

## Content check
See `docs/reine-check.md` for the comparison with the December 2026 charter and REINE.

## Onstage laptop (stage/index.html)
Generated from the original script page by `python3 tools/build_stage.py SOURCE.html stage/index.html`
(four dreams: overview, Dream II Fatou, four roles, Dream IV drawn card, common fund, projection mode with key P; FR/EN/NL/AR). Role names live in `tools/dreams.py`; after changing them run `python3 tools/dreams.py` then the build.
Fonts load from Google Fonts when online and fall back to system fonts offline.

## Not built yet
- Surtitle stepper for the spoken parts (films carry their subtitles).
- FR/EN/AR interface strings (NL later), shared by both pages.

## Licences
Code: EUPL 1.2 (see LICENSE.md). Texts and script content: CC BY-NC 4.0, as on the original script page.
Origin: adapted from https://github.com/daqhris/daqhris.github.io/blob/master/MASP_Script_Simulation.html

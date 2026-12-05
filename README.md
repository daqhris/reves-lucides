# Rêves lucides · operator console

Digital companion of the play *Rêves lucides d'une santé sans-papiers* (one repo, two pages): `stage/` for the onstage laptop, `console/` for the far laptop.
Offline operator console for the far laptop of *Rêves lucides d'une santé sans-papiers*
(Kaaistudios, Brussels, 9 December 2026). One file, no dependencies, no network, no accounts.

## Use
1. Open `console/index.html` in a browser on the far laptop (the one feeding the far beamer).
2. Choose the media files from the laptop: film 1 and film 2 (their end sounds are in the videos), one street sound per bedtime moment (6), the jackpot sound.
3. Press **Start show clock** (planned 20:30) or **Rehearsal: start now**.
4. Press **GO** (Space) each time the stage cue happens. The console plays the film, the
   notification or call overlay at the end of each film, and the ambient sound.
5. Red CUT MARK warnings appear 90 s before 21:16 and 22:05 (planned time plus live drift).

Keys: Space GO · ← back · B black · F fullscreen · J jackpot · X clear overlay · A ambient · D fade out · Esc leave stage view.

## Edit the run of show
The cue list is the `CUES` array at the top of the script in `index.html`
(minutes from 20:30, mirroring the working structure document).

## Content check
See `docs/reine-check.md` for the comparison with the December 2026 charter and REINE.

## Onstage laptop (stage/index.html)
Generated from the original script page by `python3 tools/build_stage.py SOURCE.html stage/index.html`
(four dreams: overview, Dream II Fatou, four roles, Dream IV drawn card, common fund with a « +5 € » closing-line button, projection mode with key P; FR/EN/NL/AR). Role names live in `tools/dreams.py`; after changing them run `python3 tools/dreams.py` then the build.
Fonts load from Google Fonts when online and fall back to system fonts offline.

## Not built yet
- NL subtitles by the page (films carry EN and FR, burned in).
- FR/EN/AR interface strings (NL later), shared by both pages.

## Licences
Code: EUPL 1.2 (see LICENSE.md). Texts and script content: CC BY-NC 4.0, as on the original script page.
Origin: adapted from https://github.com/daqhris/daqhris.github.io/blob/master/MASP_Script_Simulation.html

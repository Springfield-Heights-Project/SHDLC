# Event assets

## Look for ready-made assets first

Project Springfield uploads prepared asset DLCs to https://archive.org/download/season-spring. There is one zip per event or season (for example Halloween2013, Easter2014, ThemePark2018, XMAS2017), and new ones are added from time to time.

- **`4_70_NewHorizons.zip` is the most important one.** New assets are put there from time to time, so check whether it is newer than the installed copy, even when the event has its own zip.
- List the files with sizes and dates (`mtime`, Unix time) at https://archive.org/metadata/season-spring.
- The zips hold a folder that is ready to compile: no `0` and `1` files to unpack. They still have to be installed with `tstodlc`. Unzip, then run from the folder that contains it:

  ```bash
  tstodlc -p9999 --initial 4_70_NewHorizons/ <dlc>
  ```

- If the person already has a folder with that name, compare before replacing it. Theirs may be newer than the upload.

If the event isn't there, prepare its assets yourself.

## Prepare them from EA's packages

Most event images are already in the game. The limited ones are in packages with `_LTD` in the name.

1. In EA's event folder (`<dlc>/<version>_<EVENT>_*`) take one package per tier:
   - `...Menu_LTD`: `ipad3`, `ipad`, `retina`, `iphone`
   - `...Game_LTD` (characters and buildings), if there is one: `100`, `50`, `25`

   Usually the `_LTD` packages are enough. If the event has a teaser, check its packages too: THOH2018's teaser packages were needed and have no `_LTD` in the name. If a package has several `-r` revisions, one is enough.

2. Extract each one into its own folder in the assets folder (`Resources/dlc/<EVENT>/`), named without the `-r123456789-ABCDEFG` part. Inside are two files, `0` (index) and `1` (the content, a zip). Unzip `1`, then remove both. The script does all of step 2:

   ```bash
   python3 scripts/prepare_assets.py <dlc>/4_35_THOH2018_XXXXXXXXXXXX Resources/dlc/THOH2018 --match _LTD THOH2018Teaser
   ```

3. Compile from the folder that contains `<EVENT>/`:

   ```bash
   tstodlc -p9999 --initial THOH2018/ <dlc>
   ```

   Assets use priority 9999 with `--initial`. Gamescripts use `-p35000` without it.

4. Check that `<dlc>/<EVENT>/` has one zip per folder.

## Loading screen

The event's loading screen (`core-splashes-large`, `-medium`, `-small` and `res-core`) is not in the DLC packages. It comes from the app version released with the original event. Ask the person to supply those folders. Then compare them with another event's folders and compile them the same way.

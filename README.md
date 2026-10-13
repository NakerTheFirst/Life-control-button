# Life Control Button
One more feature. One more game. Suddenly it's 3 AM and tomorrow is already derailed. Life Control Button lets you pick your bedtime at PC startup, while the decision is still easy to make. Yes, it's that simple.

<br>
<p align="center"><img width="380" src="assets/gui_mode_1.png" alt="Life Control Button GUI in at-a-specific-time mode">&nbsp;<img width="380" src="assets/gui_mode_2.png" alt="Life Control Button GUI in after-a-duration mode"></p>
<p align="center">Life Control Button GUI</p>

## Features
* Schedule PC shutdown at a set time
* Schedule PC shutdown after set duration
* Glowing ember theme with a drifting CRT scanline texture
* Clean, minimalist interface
* Live countdown if you reopen the app while a shutdown is already pending
* Register the app to run at every system startup with a single flag
* Hit the Life Control Button via enter (wow!)
* Full keyboard navigation: up/down arrows adjust the value, right/left jump between sections, Tab moves through the controls

## Installation & Usage
1. Download `LifeControlButton.zip` from the [release page](https://github.com/NakerTheFirst/Life-control-button/releases/latest).
2. Unblock the zip: right-click it, Properties, tick "Unblock" (or run `Unblock-File LifeControlButton.zip` in PowerShell). Windows marks downloaded files as coming from the internet, and SmartScreen silently blocks marked exes at logon.
3. Extract it anywhere and run `LifeControlButton.exe` - it sits at the top of the folder.

Select your preferred shutdown mode:
* Choose "at a specific time" to set a target time
* Choose "after a duration" to set a countdown

Click "Get Life Control" or press Enter to schedule the shutdown.

## Run at startup
The app can register itself to launch at every logon. In PowerShell, from the extracted folder:
```powershell
.\LifeControlButton.exe --install-startup
```
Undo it with `--uninstall-startup`. This registers a scheduled task triggered by your logon, which starts ahead of the regular startup apps Windows deliberately staggers - the button greets you the moment you sit down. The task is per-user and runs with no elevated rights, so no admin prompt is involved. If the app does not start with the system, you most likely skipped step 2 above.

## Running from source
Requires Python 3.10+ and PyQt6:
```bash
git clone git@github.com:NakerTheFirst/Life-control-button.git
cd Life-control-button
pip install -r requirements.txt
pythonw main.py
```
`pythonw` avoids opening a console window.

## How the shutdown is scheduled
The app registers a one-time scheduled task named `LifeControlButtonShutdown` for the chosen clock time, so sleeping the PC in the meantime does not push the shutdown later. Ten minutes before the moment the task starts the native Windows `shutdown`, which shows its usual sign-out warning - time to reach a save point. If the PC was asleep or off at that moment, it shuts down ten minutes after you wake it or log in, for up to 3 hours afterwards; past that the task expires and the PC stays up. The task runs the exe from wherever you extracted it, so don't move the folder while a shutdown is pending.

There is deliberately no cancel button. To cancel anyway, run `schtasks /delete /tn LifeControlButtonShutdown /f` beforehand, or `shutdown /a` during the final ten minutes.

## Note
This application relies on Windows Task Scheduler and the native `shutdown` command (Windows 10 and 11), so Linux and Mac are unsupported. Feel free to contribute.

# Static Line

**[Download the Windows alpha 0.2.2](https://github.com/Breakthrough/Static-Line-Game/releases/download/v0.2.2/StaticLine-0.2.2.zip)** (1891.2 MiB) | [Setup guide with screenshots](https://breakthrough.github.io/Static-Line-Game/download/) | [Release notes](https://github.com/Breakthrough/Static-Line-Game/releases/tag/v0.2.2)

Static Line is Brandon Castellano's free single-player game built on the Source Engine. A jammed door and a phone call send Gordon Freeman on a detour through Black Mesa.

[Website](https://breakthrough.github.io/Static-Line-Game/) | [Discord](https://discord.gg/KfE4PTZuR) | [Changelog](CHANGELOG.md) | [Report a bug](https://github.com/Breakthrough/Static-Line-Game/issues/new) | [Credits](CREDITS.md)

## Before you play

You need Windows, Steam and ownership of **Half-Life 2**, **Black Mesa**, **Day of Infamy** and **Day of Defeat: Source**. You can leave those four games uninstalled. The free **Source SDK Base 2013 Singleplayer** runs the game.

> **Flashing lights**
> Static Line contains strobe effects and rapid flashes.

> **Streaming warning**
> This alpha is **not streamer-safe**. It includes copyrighted music. Before streaming on Twitch, set both **Music** and **Radio & Film** to **0** in **Settings > Audio**, click **Apply**, and test your stream audio. These controls cannot guarantee that every copyrighted sound is muted.

## Install

The installer and three game DLLs are signed by **Brandon Castellano**. Check the installer's **Properties > Digital Signatures** before opening it. Windows may still show a SmartScreen warning for a new build. [Microsoft explains Windows download warnings](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation).

<details>
<summary>How to verify the ZIP before opening it</summary>

In PowerShell, open the folder containing the ZIP and run [Get-FileHash](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash).

```powershell
Get-FileHash -Algorithm SHA256 .\StaticLine-0.2.2.zip
```

The SHA-256 should match `626c32ab3f4dd582e44ca82e6e65c85ee2ba92c7d84c4e513ddcbd39b9295d49`. If it differs, stop and download a fresh copy. Leave Windows security protections enabled.

</details>

1. Download **StaticLine-0.2.2.zip** above. If you are on the release page, choose this file under **Assets**. GitHub's source archives contain only repository files.
2. Right-click the download and choose **Extract All**. Keep all three files together. Run **Install Static Line.exe** and leave `game.zip` unopened.
3. Follow the prompts. If asked to select the SDK version, open its **Properties > Game Versions & Betas** in Steam, select **upcoming** and wait for the download to finish.
4. Click **Play**. For later sessions, use the desktop shortcut or exit Steam completely and open it again to see **Static Line** in your Library.

<details>
<summary>Manual install without the installer</summary>

1. In Steam Library, enable the **Tools** filter and install **Source SDK Base 2013 Singleplayer**. Open its **Properties > Game Versions & Betas**, choose **upcoming**, wait for downloads to finish and choose **Steam > Exit**.
2. Extract the download with **Extract All**. Use [7-Zip](https://www.7-zip.org/) for the inner `game.zip` because some files use LZMA compression. Extract it into a temporary folder.
3. Open `steamapps\sourcemods` under the folder where Steam itself is installed. Create `sourcemods` if needed. The usual path is `C:\Program Files (x86)\Steam\steamapps\sourcemods`.
4. Back up any existing `staticline` folder and move it outside `sourcemods`. Copy only the extracted `staticline` folder into `sourcemods`. Leave `manifest.json` behind.
5. Check for `steamapps\sourcemods\staticline\gameinfo.txt`. Restart Steam and launch **Static Line** from your Library.

Manual installs have no desktop shortcut or Windows uninstall entry. For update and removal steps, see **README.txt** in the ZIP.

</details>

**Updating from an older build?** The installer preserves your saves and settings. Start the chapter again from **New Game** to avoid problems with saves from older maps.

## Bug reports

[Open an issue](https://github.com/Breakthrough/Static-Line-Game/issues/new) with the version, chapter, steps to reproduce, and what you expected and observed. Mention whether loading a save changed anything. Keep logs and saves private.

The game source stays private. Brandon Castellano retains creative control. This repository accepts bug reports only. Please keep patches, artwork and story submissions out of issues.

## Credits and license

Brandon Castellano dedicates his original contributions in this public repository to the public domain under [CC0 1.0 Universal](LICENSE). Third-party games, artwork, recordings, software, fonts and trademarks retain their own terms. See [CREDITS.md](CREDITS.md) for sources and attribution.

Static Line is an independent fan project with no affiliation with or endorsement by the studios credited here.

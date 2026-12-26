# Static Line

Static Line is a free, single-player game set in the *Half-Life* universe.

I wanted to make a game set within the Half-Life universe that recreates a fun narrative driven experience that really brings Black Mesa to life. I also wanted to have some challenging high intensity combat sequences with setpiece scripted battles.

**[Download the Windows alpha v0.2.4](https://github.com/Breakthrough/Static-Line-Game/releases/download/v0.2.4/StaticLine-0.2.4.zip)** (2.04 GB) | [Trailers and screenshots](https://breakthrough.github.io/Static-Line-Game/) | [Release notes](https://github.com/Breakthrough/Static-Line-Game/releases/tag/v0.2.4) | [Changelog](CHANGELOG.md)

## Before you play

You'll need **Windows 10 or 11 (64-bit)**. You must own **Half-Life 2**, **Day of Defeat: Source**, **Black Mesa**, and **Day of Infamy** on Steam. You can leave all four uninstalled.

> **Flashing lights**<br>
> Strobe effects and rapid flashes may trigger seizures in people with photosensitive epilepsy.
>
> **Streaming**<br>
> This alpha contains copyrighted music. In **Settings > Audio**, turn off **Link volumes**, set **Music** and **Radio & Film** to **0**, click **Apply**, and test your stream. Some copyrighted audio may still play.

## Install

[Setup guide with screenshots](https://breakthrough.github.io/Static-Line-Game/download/#setup) | [Manual install](https://breakthrough.github.io/Static-Line-Game/download/#manual) | [Controls and troubleshooting](https://breakthrough.github.io/Static-Line-Game/support/)

<details>
<summary>Verify the ZIP and installer</summary>

In the download folder, run this PowerShell command.

```powershell
(Get-FileHash -Algorithm SHA256 .\StaticLine-0.2.4.zip).Hash
```

The SHA-256 should match `776d7f8a73ee1d3efc7aae37137b43434a6b00fecfaa221721036d61d6bd8b58`. Ignore letter case. If it differs, delete the ZIP and download it again.

**Brandon Castellano** signed the installer and three game DLLs. [Windows SmartScreen](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation) may still warn about a new build. Leave Windows security protections enabled.

</details>

1. Right-click `StaticLine-0.2.4.zip` and choose **Extract All**. Keep the three files together. Leave `game.zip` unopened.
2. Check **Properties > Digital Signatures** on **Install Static Line.exe**. Run it only if the signature is valid and the signer is **Brandon Castellano**.
3. Install the free **Source SDK Base 2013 Singleplayer** when prompted. In Steam, open the SDK's **Properties > Game Versions & Betas**, select **upcoming**, and wait for the update.
4. Click **Install**, then **Play**. Choose **New Game > Prologue**.

To use the desktop shortcut or Steam Library, choose **Steam > Exit** after your first install, then reopen Steam.

**Updating?** Choose **Update** to keep your saves and settings. After updating, restart your chapter from **New Game**. Older saves may fail on changed maps.

## Get involved

Want to voice a character or animate a scene? [Volunteer on Discord](https://discord.gg/B6CyMEZxUq).

[GitHub issues](https://github.com/Breakthrough/Static-Line-Game/issues/new) are for bugs only. Include your version, chapter, and steps to reproduce the bug. Say what you expected, what happened, and whether loading a save helped. Keep logs and saves private.

## Credits and license

I dedicate my original contributions in this public repository to the public domain under [CC0 1.0 Universal](LICENSE). The game source is private. Third-party works and trademarks keep their own terms. See the [credits and asset sources](CREDITS.md).

Static Line is an independent fan project. The credited studios have no affiliation with it and do not endorse it.

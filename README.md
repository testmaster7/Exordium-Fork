# Exordium Fork

[Download for Fabric 1.21.11](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.1/exordium-fork-2.1.1-fork.1%2B1.21.11.jar) · [Discord](https://discord.gg/1989xcpvp)

Fork made by testmaster7. Based on [Exordium 2.1.1](https://github.com/tr7zw/Exordium/tree/2.1.1) by tr7zw and katietheqt.

## Install

1. Use Java 21, Fabric Loader 0.18.4 or newer, and [Fabric API for 1.21.11](https://modrinth.com/mod/fabric-api/versions?g=1.21.11).
2. Remove the original Exordium JAR. The fork keeps its mod ID and reads the same `config/exordium.json`.
3. Put the fork JAR in your client’s mods folder. Join a world and press **Y**. You can rebind it in Controls. Mod Menu is optional.

## Settings

| Tab | Option | Default |
| --- | --- | --- |
| General Options | Enable Exordium | ON |
| General Options | UI Framerate | 30 FPS |
| Crosshair | Exordium Crosshair | OFF |

With **Exordium Crosshair** off, Minecraft draws the crosshair after the cached HUD every frame. This preserves the normal background-dependent colors and attack indicator. Turning it on restores the original cached behavior, which can make the crosshair white. Turning off Exordium bypasses both caching paths. Click **Done** to save.

HUD caching can cause visual issues with other mods. The separate crosshair adds a rendering pass. FPS gains depend on the workload and hardware. Please report fork issues [here](https://github.com/testmaster7/Exordium-Fork/issues).

## Build

From the repository root, run `python build.py` with Python 3.9+, curl and JDK 21 on PATH. The resulting JAR is in `build/`. The build verifies SHA-256 hashes in `inputs.json`, remaps the Minecraft client locally to Fabric intermediary names, compiles the Java overrides in `fork/` and overlays those classes and metadata on the verified upstream Fabric release. Minecraft classes are excluded from the output.

The unmodified upstream sources are in `upstream/`. See [NOTICE.txt](NOTICE.txt), [COPYING](COPYING) and [the original license](upstream/LICENSE).

## In-game settings

![General options in Minecraft 1.21.11](screenshots/general.png)

![Separate Crosshair tab with Exordium Crosshair off](screenshots/crosshair.png)

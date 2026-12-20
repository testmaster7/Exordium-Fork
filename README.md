# Exordium Fork

made by testmaster7 & deiwoh7 · [Discord](https://discord.gg/1989xcpvp) · [Latest release](https://github.com/testmaster7/Exordium-Fork/releases/tag/v2026.12.19)

## Fabric downloads

Choose one JAR for your exact Minecraft version. Remove any older copy from your mods folder. Install the matching [Fabric API](https://modrinth.com/mod/fabric-api). Use Java 21 for 1.21.x or Java 25 for 26.x.

[Mod Menu](https://modrinth.com/mod/modmenu) is optional. Open **Mods → Exordium Fork → Configure** to change settings. The interface follows Minecraft’s language setting for Spanish, French, German and Japanese, with English as the fallback.

| Minecraft | Download |
| --- | --- |
| 26.4 | [Download 26.4](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B26.4.jar) |
| 26.3 | [Download 26.3](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B26.3.jar) |
| 26.2 | [Download 26.2](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B26.2.jar) |
| 26.1.2 | [Download 26.1.2](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B26.1.2.jar) |
| 26.1.1 | [Download 26.1.1](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B26.1.1.jar) |
| 26.1 | [Download 26.1](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B26.1.jar) |
| 1.21.11 | [Download 1.21.11](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B1.21.11.jar) |
| 1.21.10 | [Download 1.21.10](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B1.21.10.jar) |
| 1.21.9 | [Download 1.21.9](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B1.21.9.jar) |
| 1.21.8 | [Download 1.21.8](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B1.21.8.jar) |
| 1.21.7 | [Download 1.21.7](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B1.21.7.jar) |
| 1.21.6 | [Download 1.21.6](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B1.21.6.jar) |
| 1.21.5 | [Download 1.21.5](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B1.21.5.jar) |
| 1.21.4 | [Download 1.21.4](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B1.21.4.jar) |
| 1.21.3 | [Download 1.21.3](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B1.21.3.jar) |
| 1.21.2 | [Download 1.21.2](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B1.21.2.jar) |
| 1.21.1 | [Download 1.21.1](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B1.21.1.jar) |
| 1.21 | [Download 1.21](https://github.com/testmaster7/Exordium-Fork/releases/download/v2026.12.19/exordium-fork-2.1.1-fork.4%2B1.21.jar) |

Fork made by testmaster7 & deiwoh7. Based on [Exordium 2.1.1](https://github.com/tr7zw/Exordium/tree/2.1.1) by tr7zw and katietheqt.

## Install on 1.21.11

1. Use Java 21, Fabric Loader 0.18.4 or newer, and [Fabric API for 1.21.11](https://modrinth.com/mod/fabric-api/versions?g=1.21.11).
2. Remove the original Exordium JAR. The fork keeps its mod ID and reads the same `config/exordium.json`.
3. Put the fork JAR in your client’s mods folder. Join a world and press **Y**. You can rebind it in Controls. Mod Menu is optional.

## Walksy Crosshair Addons

Leave **Exordium Crosshair** off for adaptive vanilla colors. When WalksyLib provides its HUD fallback, Exordium Fork lets it draw indicators with the cached HUD and skips the second indicator draw. Icons can refresh at the HUD rate. Walksy is optional.

## Settings

| Tab | Option | Default |
| --- | --- | --- |
| General Options | Enable Exordium | ON |
| General Options | UI Framerate | 30 FPS |
| Crosshair | Exordium Crosshair | OFF |

With **Exordium Crosshair** off, Minecraft draws the crosshair after the cached HUD every frame. This preserves the normal background-dependent colors and attack indicator. Turning it on restores the original cached behavior, which can make the crosshair white. Turning off Exordium bypasses both caching paths. Click **Done** to save.

HUD caching can cause visual issues with other mods. The separate crosshair adds a rendering pass. FPS gains depend on the workload and hardware. Please report fork issues [here](https://github.com/testmaster7/Exordium-Fork/issues).

## Build for 1.21.11

From the repository root, run `python build.py` with Python 3.9+, curl and JDK 21 on PATH. The resulting JAR is in `build/`. The build verifies SHA-256 hashes in `inputs.json`, remaps the Minecraft client locally to Fabric intermediary names, compiles the Java overrides in `fork/` and overlays those classes and metadata on the verified upstream Fabric release. Minecraft classes are excluded from the output.

The unmodified upstream sources are in `upstream/`. See [NOTICE.txt](NOTICE.txt), [COPYING](COPYING) and [the original license](upstream/LICENSE).

## Building other targets

Use JDK 25 and prepare the matching game and mappings with the [Legacy 1.1.3 build script](https://github.com/testmaster7/Legacy-Crosshair-Engine/tree/v1.1.3/ports). Run `python ports/port.py 26.4 ../Legacy-Crosshair-Engine/ports/build` after building the same version there. The output and generated Java sources are in the matching game directory.

## In-game settings on 1.21.11

![General options in Minecraft 1.21.11](screenshots/general.png)

![Separate Crosshair tab with Exordium Crosshair off](screenshots/crosshair.png)

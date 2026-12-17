# Exordium Fork

[Download for Fabric 1.21.11](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B1.21.11.jar) · [Discord](https://discord.gg/1989xcpvp)

Fork made by testmaster7. Based on [Exordium 2.1.1](https://github.com/tr7zw/Exordium/tree/2.1.1) by tr7zw and katietheqt.

## Downloads for Fabric 1.21 through 26.4

Press **Y** and set **Exordium Crosshair** to **OFF** for live crosshair rendering. Remove any original or older Exordium JAR first. The 1.21.11 build retains the two-tab interface. Other versions use compact controls for the same three settings.

Install one matching JAR with Fabric Loader 0.20.1 or newer and the matching Fabric API. Use Java 21 for 1.21.x and Java 25 for 26.x. Remove the old JAR before updating.

Checked with Fabric Loader at pre-launch. Visual testing with third-party elytra indicators is pending.

[26.4](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B26.4.jar) · [26.3](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B26.3.jar) · [26.2](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B26.2.jar) · [26.1.2](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B26.1.2.jar) · [26.1.1](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B26.1.1.jar) · [26.1](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B26.1.jar) · [1.21.11](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B1.21.11.jar) · [1.21.10](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B1.21.10.jar) · [1.21.9](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B1.21.9.jar) · [1.21.8](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B1.21.8.jar) · [1.21.7](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B1.21.7.jar) · [1.21.6](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B1.21.6.jar) · [1.21.5](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B1.21.5.jar) · [1.21.4](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B1.21.4.jar) · [1.21.3](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B1.21.3.jar) · [1.21.2](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B1.21.2.jar) · [1.21.1](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B1.21.1.jar) · [1.21](https://github.com/testmaster7/Exordium-Fork/releases/download/v2.1.1-fork.2/exordium-fork-2.1.1-fork.2%2B1.21.jar)

Made by testmaster7 · [Discord](https://discord.gg/1989xcpvp)

## Install on 1.21.11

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

## Build for 1.21.11

From the repository root, run `python build.py` with Python 3.9+, curl and JDK 21 on PATH. The resulting JAR is in `build/`. The build verifies SHA-256 hashes in `inputs.json`, remaps the Minecraft client locally to Fabric intermediary names, compiles the Java overrides in `fork/` and overlays those classes and metadata on the verified upstream Fabric release. Minecraft classes are excluded from the output.

The unmodified upstream sources are in `upstream/`. See [NOTICE.txt](NOTICE.txt), [COPYING](COPYING) and [the original license](upstream/LICENSE).

## Building other targets

Use JDK 25 and prepare the matching game and mappings with the [Legacy 1.1.3 build script](https://github.com/testmaster7/Legacy-Crosshair-Engine/tree/v1.1.3/ports). Run `python ports/port.py 26.4 ../Legacy-Crosshair-Engine/ports/build` after building the same version there. The output and generated Java sources are in the matching game directory.

## In-game settings on 1.21.11

![General options in Minecraft 1.21.11](screenshots/general.png)

![Separate Crosshair tab with Exordium Crosshair off](screenshots/crosshair.png)

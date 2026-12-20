package dev.tr7zw.exordium.mixin;
import dev.tr7zw.exordium.CrosshairPass;
import net.fabricmc.loader.api.FabricLoader;
import org.spongepowered.asm.mixin.*;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

// Let WalksyLib's endHudPass fallback own the icons; vanilla stays live.
@Pseudo
@Mixin(targets="main.walksy.lib.core.hud.HudSpaces", remap=false)
public abstract class WalksyHudMixin {
    @Unique private boolean exordiumFork$cachedIcons;
    @Inject(method="endHudPass(Lmain/walksy/lib/core/render/WLGraphics2D;)V",at=@At("RETURN"),require=0,remap=false)
    private void exordiumFork$observe(CallbackInfo ci) {
        if (!exordiumFork$cachedIcons && CrosshairPass.pending && FabricLoader.getInstance().isModLoaded("crosshairaddons")) {
            exordiumFork$cachedIcons=true;
            System.out.println("[Exordium Fork] Walksy compatibility: HUD fallback detected, keeping indicators on cached HUD.");
        }
    }
    @Inject(method="renderWithCrosshair(Lmain/walksy/lib/core/render/WLGraphics2D;)V",at=@At("HEAD"),cancellable=true,require=0,remap=false)
    private void exordiumFork$avoidRepeat(CallbackInfo ci) {
        if (CrosshairPass.drawing && exordiumFork$cachedIcons) ci.cancel();
    }
}

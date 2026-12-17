package dev.tr7zw.exordium.mixin;

import dev.tr7zw.exordium.CrosshairPass;
import net.fabricmc.fabric.api.client.rendering.v1.hud.*;
import net.fabricmc.fabric.impl.client.rendering.hud.HudElementRegistryImpl;
import net.minecraft.*;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

// Gate the whole Fabric group, independent of element replacement order.
@Mixin(value=HudElementRegistryImpl.RootLayer.class, remap=false)
public abstract class LiveLayerMixin {
    @Inject(method="render", at=@At("HEAD"), cancellable=true, remap=false)
    private void exordiumFork$defer(class_332 g, class_9779 t, HudElement vanilla, CallbackInfo ci) {
        if (CrosshairPass.pending && (Object)this == HudElementRegistryImpl.getRoot(VanillaHudElements.CROSSHAIR))
            ci.cancel();
    }
}

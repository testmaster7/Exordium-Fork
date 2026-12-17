// Exordium Fork, testmaster7. Minecraft 1.21.11 Fabric intermediary names.
package dev.tr7zw.exordium.mixin;

import com.llamalad7.mixinextras.injector.wrapoperation.Operation;
import com.llamalad7.mixinextras.injector.wrapoperation.WrapOperation;
import com.mojang.blaze3d.buffers.GpuBufferSlice;
import dev.tr7zw.exordium.CrosshairPass;
import dev.tr7zw.exordium.ExordiumModBase;
import net.minecraft.*;
import net.fabricmc.fabric.api.client.rendering.v1.hud.VanillaHudElements;
import net.fabricmc.fabric.impl.client.rendering.hud.HudElementRegistryImpl;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.Final;
import org.spongepowered.asm.mixin.injection.At;

@Mixin(value = class_757.class, remap = false)
public abstract class GameRendererMixin {
    @Shadow @Final private class_11246 field_59966;
    // This call happens even when Exordium cancels Gui.render on a cached frame.
    @WrapOperation(method = "method_3192", at = @At(value = "INVOKE",
        target = "Lnet/minecraft/class_329;method_1753(Lnet/minecraft/class_332;Lnet/minecraft/class_9779;)V"))
    private void exordiumFork$extract(class_329 gui, class_332 graphics, class_9779 delta, Operation<Void> call) {
        var mod = ExordiumModBase.instance;
        CrosshairPass.pending = mod != null && !mod.config.cacheCrosshair && mod.getMainBuffer().enabled();
        call.call(gui, graphics, delta);
    }

    // The original render empties GuiRenderState and composites the HUD. Submit vanilla
    // crosshair geometry against the actual world target before GuiRenderer.endFrame.
    @WrapOperation(method = "method_3192", at = @At(value = "INVOKE",
        target = "Lnet/minecraft/class_11228;method_70890(Lcom/mojang/blaze3d/buffers/GpuBufferSlice;)V"))
    private void exordiumFork$submit(class_11228 renderer, GpuBufferSlice fog, Operation<Void> call,
            class_9779 delta, boolean tick) {
        boolean separate = CrosshairPass.pending;
        CrosshairPass.pending = false;
        call.call(renderer, fog);
        if (!separate) return;
        var client = class_310.method_1551();
        if (client.field_1690.field_1842 || client.field_1755 != null || client.method_18506() != null) return;
        CrosshairPass.drawing = true;
        try {
            var graphics = new class_332(client, field_59966, 0, 0);
            HudElementRegistryImpl.getRoot(VanillaHudElements.CROSSHAIR).render(graphics, delta,
                ((CrosshairInvoker)client.field_1705)::exordiumFork$renderCrosshair);
            renderer.method_70890(fog);
        } finally {
            CrosshairPass.drawing = false;
        }
    }
}

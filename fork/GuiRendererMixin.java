// Adapted by testmaster7, 2026-12-16, from tr7zw/Exordium 2.1.1.
package dev.tr7zw.exordium.mixin;

import java.util.List;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

import com.llamalad7.mixinextras.injector.wrapoperation.Operation;
import com.llamalad7.mixinextras.injector.wrapoperation.WrapOperation;
import com.mojang.blaze3d.buffers.GpuBufferSlice;
import com.mojang.blaze3d.systems.RenderPass;

import dev.tr7zw.exordium.ExordiumModBase;
import dev.tr7zw.exordium.components.BufferInstance;
import net.minecraft.class_11228;
import dev.tr7zw.exordium.CrosshairPass;

@Mixin(value = class_11228.class, remap = false)
public class GuiRendererMixin {

    @Shadow
    private List<RenderPass.class_10884> field_59915;

    @WrapOperation(method = "method_70890", at = {
            @At(value = "INVOKE", target = "Lnet/minecraft/class_11228;method_71291(Lcom/mojang/blaze3d/buffers/GpuBufferSlice;)V"), })
    private void drawWrapper(class_11228 guiRenderer, GpuBufferSlice gpuBufferSlice, final Operation<Void> operation) {
        if (CrosshairPass.drawing) {
            operation.call(guiRenderer, gpuBufferSlice);
            return;
        }
        if (!this.field_59915.isEmpty() && ExordiumModBase.instance != null) {
            BufferInstance buffer = ExordiumModBase.instance.getMainBuffer();
            if (!buffer.renderBuffer()) {
                operation.call(guiRenderer, gpuBufferSlice);
            }
            buffer.postRender();
        }
    }

}

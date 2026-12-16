package dev.tr7zw.exordium.mixin;

import net.minecraft.class_329;
import net.minecraft.class_332;
import net.minecraft.class_9779;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.gen.Invoker;

@Mixin(value = class_329.class, remap = false)
public interface CrosshairInvoker {
    @Invoker("method_1736")
    void exordiumFork$renderCrosshair(class_332 graphics, class_9779 delta);
}

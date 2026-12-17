// Fabric 1.21.11 fork by testmaster7, based on Exordium 2.1.1.
package dev.tr7zw.exordium;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.minecraft.class_304;
import org.lwjgl.glfw.GLFW;

public class ExordiumMod extends ExordiumModBase implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        super.onInitialize();
        var settings = KeyBindingHelper.registerKeyBinding(new class_304(
                "key.exordium.settings", GLFW.GLFW_KEY_Y, class_304.class_11900.field_62556));
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            while (settings.method_1436()) {
                if (client.field_1755 == null && client.field_1724 != null && client.method_18506() == null)
                    client.method_1507(createConfigScreen(null));
            }
        });
    }
}

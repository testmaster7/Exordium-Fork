// Adapted by testmaster7, 2026-12-16, from tr7zw/Exordium 2.1.1.
package dev.tr7zw.exordium.versionless.config;




public class Config {

    public int configVersion = 3;
    public ComponentSettings globalSettings = new ComponentSettings(true, 30);
    public boolean iKnowThisIsNotAnActivelyDevelopedMod = false;

    public boolean cacheCrosshair = false;
    public static class ComponentSettings {
        private boolean enabled = true;
        private int maxFps = 10;
        public boolean isEnabled() { return enabled; }
        public int getMaxFps() { return maxFps; }
        public void setEnabled(boolean v) { enabled = v; }
        public void setMaxFps(int v) { maxFps = v; }

        public ComponentSettings(boolean enabled, int maxFps) {
            this.enabled = enabled;
            this.maxFps = maxFps;
        }

        public ComponentSettings(boolean enabled, int maxFps, boolean forceBlend) {
            this.enabled = enabled;
            this.maxFps = maxFps;
        }
    }

}

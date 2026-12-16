// Render thread only. The first flag covers HUD extraction, the second covers GPU submission.
package dev.tr7zw.exordium;

public final class CrosshairPass {
    private CrosshairPass() {}
    public static boolean pending;
    public static boolean drawing;
}

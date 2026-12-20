"""Generate and compile the fork against a prepared Legacy ports/build/<version> directory."""
from pathlib import Path
import sys,os,shutil,json,zipfile,subprocess
root=Path(__file__).resolve().parents[1]
g=sys.argv[1]
os.chdir(Path(sys.argv[2]).resolve()/g)
old=g.startswith('1.')
v=int((g+'.0').split('.')[2]) if old else 100+int(g.split('.')[1])
if v==11:raise SystemExit('Use python build.py for 1.21.11')
src=Path('forksrc');src.mkdir(exist_ok=True)
for p in src.glob('*.java'):p.unlink()
modern=v>=6
gui='Hud' if v>=102 else 'Gui'
graphics='GuiGraphicsExtractor' if not old else 'GuiGraphics'
render='render' if old else 'extractRenderState'
delta='' if v==104 else ', DeltaTracker dt'
args='g' if v==104 else 'g,dt'
screen='mc.gui.screen()' if v>=102 else 'mc.screen'
overlay='mc.gui.overlay()' if v>=102 else 'mc.getOverlay()'
target='mc.gameRenderer.mainRenderTarget()' if v>=102 else 'mc.getMainRenderTarget()'
hidden='((Hud)(Object)this).isHidden()' if v>=102 else 'mc.options.hideGui'
imports="""package dev.tr7zw.exordium.port;
import net.minecraft.client.*;
import net.minecraft.client.gui.*;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;
import com.mojang.blaze3d.pipeline.*;
import com.mojang.blaze3d.systems.RenderSystem;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.*;
import org.spongepowered.asm.mixin.gen.Invoker;
import com.llamalad7.mixinextras.injector.wrapmethod.WrapMethod;
import com.llamalad7.mixinextras.injector.wrapoperation.Operation;
"""
if modern:imports+='''import net.fabricmc.fabric.api.client.rendering.v1.hud.*;
import net.fabricmc.fabric.impl.client.rendering.hud.HudElementRegistryImpl;
import net.minecraft.client.gui.render.GuiRenderer;
'''
def write(name,s):
 header=imports.replace('package dev.tr7zw.exordium.port;', 'package dev.tr7zw.exordium.port.mixin;\nimport dev.tr7zw.exordium.port.*;') if name.endswith('Mixin') else imports
 (src/(name+'.java')).write_text(header+s)
helper='KeyBindingHelper' if old else 'KeyMappingHelper'
key='InputConstants.Type.KEYBOARD,InputConstants.KEY_Y' if v>=103 else 'InputConstants.Type.KEYSYM,89'
cat='KeyMapping.Category.MISC' if v>=9 else '"key.categories.misc"'
write('Port',f'''import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.{"keybinding" if old else "keymapping"}.v1.{helper};
import net.fabricmc.loader.api.FabricLoader;
import com.mojang.blaze3d.platform.InputConstants;
import java.nio.file.*;
import com.google.gson.*;
public final class Port implements ClientModInitializer {{
    static final Path file=FabricLoader.getInstance().getConfigDir().resolve("exordium.json");
    static JsonObject config=new JsonObject(), general=new JsonObject();
    public static boolean enabled=true, cached=false;
    public static int fps=30;
    public void onInitializeClient() {{
        try {{
            if(Files.exists(file)) config=JsonParser.parseString(Files.readString(file)).getAsJsonObject();
            if(config.has("globalSettings"))general=config.getAsJsonObject("globalSettings");
            if(general.has("enabled"))enabled=general.get("enabled").getAsBoolean();
            if(general.has("maxFps"))fps=Math.max(1,Math.min(360,general.get("maxFps").getAsInt()));
            if(config.has("cacheCrosshair"))cached=config.get("cacheCrosshair").getAsBoolean();
        }} catch(Exception e){{System.err.println("Exordium settings: "+e);}}
        var key={helper}.{"registerKeyBinding" if old else "registerKeyMapping"}(new KeyMapping("exordium_fork.open",{key},{cat}));
        ClientTickEvents.END_CLIENT_TICK.register(mc->{{while(key.consumeClick())if(mc.player!=null && {screen}==null)
            mc.{"gui." if v>=102 else ""}setScreen(new OptionsScreen());}});
    }}
    static void save(){{
        general.addProperty("enabled",enabled);general.addProperty("maxFps",fps);
        config.add("globalSettings",general);config.addProperty("cacheCrosshair",cached);
        config.addProperty("configVersion",3);
        try{{Files.writeString(file,new GsonBuilder().setPrettyPrinting().create().toJson(config));}}
        catch(Exception e){{System.err.println("Exordium settings: "+e);}}
        Cache.next=0;
    }}
    static class OptionsScreen extends Screen {{
        OptionsScreen(){{super(Component.literal("Exordium Fork"));}}
        void row(int i,String label,Runnable action){{
            addRenderableWidget(Button.builder(Component.literal(label),b->{{action.run();save();rebuildWidgets();}})
              .bounds(width/2-105,height/2-52+i*26,210,20).build());
        }}
        protected void init(){{
            row(0,net.minecraft.locale.Language.getInstance().getOrDefault("exordium_fork.ui.89ce53b8","Enable Exordium: {{}}").replace("{{}}","")+(enabled?net.minecraft.locale.Language.getInstance().getOrDefault("exordium_fork.ui.9df","ON"):net.minecraft.locale.Language.getInstance().getOrDefault("exordium_fork.ui.1314f","OFF")),()->enabled=!enabled);
            row(1,net.minecraft.locale.Language.getInstance().getOrDefault("exordium_fork.ui.6bb409a9","UI Framerate: {{}}").replace("{{}}","")+fps,()->fps=switch(fps){{case 10->20;case 20->30;case 30->45;case 45->60;case 60->90;case 90->120;case 120->144;default->10;}});
            row(2,net.minecraft.locale.Language.getInstance().getOrDefault("exordium_fork.ui.5bd2837d","Exordium Crosshair: {{}}").replace("{{}}","")+(cached?net.minecraft.locale.Language.getInstance().getOrDefault("exordium_fork.ui.9df","ON"):net.minecraft.locale.Language.getInstance().getOrDefault("exordium_fork.ui.1314f","OFF")),()->cached=!cached);
            addRenderableWidget(Button.builder(Component.literal(net.minecraft.locale.Language.getInstance().getOrDefault("exordium_fork.ui.2097a2","Done")),b->onClose()).bounds(width/2-105,height/2+32,210,20).build());
        }}
    }}
}}
''')
new='w,h,true,false' if v<2 else 'w,h,true' if v<5 else '"Exordium",w,h,true' if v<102 else '"Exordium",w,h,true,com.mojang.blaze3d.GpuFormat.RGBA8_UNORM' if v==102 else '"Exordium",w,h,com.mojang.renderpearl.api.GpuFormat.RGBA8_UNORM,com.mojang.renderpearl.api.GpuFormat.D32_FLOAT'
clear='buffer.setClearColor(0,0,0,0);buffer.clear('+('false' if v<2 else '')+');buffer.bindWrite(true);' if v<5 else 'RenderSystem.getDevice().createCommandEncoder().clearColorAndDepthTextures(buffer.getColorTexture(),'+('new org.joml.Vector4f()' if v>=102 else '0')+',buffer.getDepthTexture(),1.0);'
blit='''main.bindWrite(true);
        RenderSystem.enableBlend();RenderSystem.blendFuncSeparate(1,771,1,771);
        buffer.'''+('blitToScreen(main.width,main.height,false);' if v<2 else 'blitAndBlendToScreen(main.width,main.height);')+'''
        RenderSystem.defaultBlendFunc();RenderSystem.disableBlend();''' if v<5 else 'buffer.blitAndBlendToTexture(main.getColorTexture'+('' if v==5 else 'View')+'()'+(',main.getDepthTextureView()' if v in [102,103] else '')+');'
write('Cache',f'''public final class Cache {{
    public static RenderTarget buffer,main;
    public static boolean capturing,defer,active,refresh;
    public static long next;
    public static int scaledW,scaledH;
    public static Runnable live;
    public static void begin({graphics} g){{
        Minecraft mc=Minecraft.getInstance();
        main={target};
        int w=main.width,h=main.height;
        boolean resized=buffer==null || buffer.width!=w || buffer.height!=h;
        refresh=resized || scaledW!=g.guiWidth() || scaledH!=g.guiHeight() || System.nanoTime()>=next;
        scaledW=g.guiWidth();scaledH=g.guiHeight();
        if(resized){{
            if(buffer!=null)buffer.destroyBuffers();
            buffer=new TextureTarget({new});
        }}
        active=true;
        defer=!Port.cached;
    }}
    public static void capture(){{
        {clear}
        capturing=true;
    }}
    public static void composite(){{
        capturing=false;
        {blit}
        if(refresh) next=System.nanoTime()+1000000000L/Port.fps;
    }}
    public static void finish(){{active=false;capturing=false;defer=false;live=null;}}
}}
''')
write('TargetMixin',f'''@Mixin({"net.minecraft.client.renderer.GameRenderer" if v>=102 else "Minecraft"}.class)
public abstract class TargetMixin {{
    @Inject(method="{"method_1522" if old else "mainRenderTarget" if v>=102 else "getMainRenderTarget"}",at=@At("HEAD"),cancellable=true)
    private void fork$target(CallbackInfoReturnable<RenderTarget> ci){{
        if(Cache.capturing)ci.setReturnValue(Cache.buffer);
    }}
}}
''')
cross='method_1736' if old else 'extractCrosshair'
write('InvokerMixin',f'''@Mixin({gui}.class)
public interface InvokerMixin {{
    @Invoker("{cross}") void fork$crosshair({graphics} g{delta});
}}
''')
if modern:
 write('LayerMixin',f'''@Mixin(value=HudElementRegistryImpl.RootLayer.class,remap=false)
public abstract class LayerMixin {{
    @Inject(method="{render}",at=@At("HEAD"),cancellable=true,remap=false)
    private void fork$defer({graphics} g{delta},HudElement vanilla,CallbackInfo ci){{
        if(Cache.defer && (Object)this==HudElementRegistryImpl.getRoot(VanillaHudElements.CROSSHAIR))ci.cancel();
    }}
}}
''')
 fog=v<102
 write('SubmitMixin',f'''@Mixin(GuiRenderer.class)
public abstract class SubmitMixin {{
    @WrapMethod(method="{"method_70890" if old else "render"}")
    private void fork$submit({"com.mojang.blaze3d.buffers.GpuBufferSlice fog," if fog else ""}Operation<Void> original){{
        if(!Cache.active){{original.call({"fog" if fog else ""});return;}}
        try {{
            if(Cache.refresh){{
                Cache.capture();
                try{{original.call({"fog" if fog else ""});}}finally{{Cache.capturing=false;}}
            }}
            Cache.composite();
            Cache.defer=false;
            if(Cache.live!=null)Cache.live.run();
            if(!Cache.refresh || Cache.live!=null)original.call({"fog" if fog else ""});
        }}finally{{Cache.finish();}}
    }}
}}
''')
 body=f'''if(Cache.defer)Cache.live=()->HudElementRegistryImpl.getRoot(VanillaHudElements.CROSSHAIR)
            .{render}({args},((InvokerMixin)(Object)this)::fork$crosshair);
        try{{if(Cache.refresh) original.call({args});}}
        catch(Throwable t){{Cache.finish();throw t;}}
        finally{{Cache.defer=false;}}'''
else:
 body=f'''try{{
            g.flush();
            if(Cache.refresh){{
                Cache.capture();
                try{{original.call(g,dt);g.flush();}}finally{{Cache.capturing=false;}}
            }}
            Cache.composite();
            if(Cache.defer){{
                Cache.defer=false;
                ((InvokerMixin)(Object)this).fork$crosshair(g,dt);
                g.flush();
            }}
        }}finally{{Cache.finish();}}'''
skip='' if modern else '''@Inject(method="method_1736",at=@At("HEAD"),cancellable=true)
    private void fork$defer(GuiGraphics g,DeltaTracker t,CallbackInfo ci){if(Cache.defer)ci.cancel();}'''
write('HudMixin',f'''@Mixin(value={gui}.class,priority=1500)
public abstract class HudMixin {{
    {skip}
    @WrapMethod(method="{"method_1753" if old else render}")
    private void fork$hud({graphics} g{delta},Operation<Void> original){{
        Minecraft mc=Minecraft.getInstance();
        Cache.finish();
        if(!Port.enabled || {hidden} || mc.player==null || {screen}!=null || {overlay}!=null){{
            Cache.next=0;original.call({args});return;
        }}
        Cache.begin(g);
        {body}
    }}
}}
''')
shutil.copyfile(root/'ports/WalksyHudMixin.java',src/'WalksyHudMixin.java')
def run(*a):subprocess.run(a,check=True)
shutil.rmtree('xclasses',ignore_errors=True)
run('javac','-proc:none','--release','21' if old else '25','-cp','named.jar:fapi.jar:lib/*','-d','xclasses',*src.glob('*.java'))
run('jar','cf','x.jar','-C','xclasses','.')
if old:
 Path('xinter.jar').unlink(missing_ok=True)
 run('java','-jar','tr.jar','x.jar','xinter.jar','maps.tiny','named','intermediary','named.jar','fapi.jar')
with zipfile.ZipFile('xinter.jar' if old else 'x.jar') as z, zipfile.ZipFile('exordium-fork-2.1.1-fork.4+'+g+'.jar','w',8) as out:
 for n in z.namelist():
  if n.endswith('.class'):out.writestr(n,z.read(n))
 out.writestr('fabric.mod.json',json.dumps(dict(schemaVersion=1,id='exordium',version='2.1.1-fork.4+'+g,name='Exordium Fork',authors=['testmaster7','deiwoh7','tr7zw','katietheqt'],description='HUD cache and live crosshair. Press Y for settings. made by testmaster7 & deiwoh7. https://discord.gg/1989xcpvp',license='GPL-3.0-only',environment='client',entrypoints={'client':['dev.tr7zw.exordium.port.Port']},mixins=['exordium.port.mixins.json'],depends={'minecraft':g,'java':'>=21' if old else '>=25','fabricloader':'>=0.20.1','fabric-api':'*'})))
 out.writestr('exordium.port.mixins.json',json.dumps({'required':True,'package':'dev.tr7zw.exordium.port.mixin','compatibilityLevel':'JAVA_21' if old else 'JAVA_25','client':sorted(p.stem for p in src.glob('*Mixin.java')),'injectors':{'defaultRequire':1}}))
 for n in ['NOTICE.txt','COPYING']:out.write(root/n,n)

 for lang in (root/"upstream/src/main/resources/assets/exordium/lang").glob("*.json"):out.write(lang,"assets/exordium/lang/"+lang.name)

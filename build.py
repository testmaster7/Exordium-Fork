"""Build the Fabric 1.21.11 fork with Python 3.9+, JDK 21 and curl."""
import concurrent.futures, hashlib, json, os, shutil, subprocess, zipfile
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
root = Path.cwd()
work = root / "build"
work.mkdir(exist_ok=True)
inputs = json.loads(Path("inputs.json").read_text())
def fetch(name):
    url, digest = inputs[name]
    path = work / name
    path.parent.mkdir(exist_ok=True)
    if not path.exists():
        subprocess.run(["curl", "-fsSL", "--retry", "3", url, "-o", str(path)], check=True)
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        path.unlink()
        raise ValueError("Checksum mismatch for " + name)

with concurrent.futures.ThreadPoolExecutor(6) as pool:
    list(pool.map(fetch, inputs))
os.chdir(work)
for folder in ["classes", "nested"]:
    if Path(folder).exists():
        shutil.rmtree(folder)
    Path(folder).mkdir()
with zipfile.ZipFile("inter.jar") as mappings:
    Path("inter.tiny").write_bytes(mappings.read("mappings/mappings.tiny"))
Path("mapped.jar").unlink(missing_ok=True)
subprocess.run(["java", "-Xmx2G", "-jar", "tr.jar", "mc.jar", "mapped.jar",
                "inter.tiny", "official", "intermediary"], check=True)
for jar in ["base.jar", "fabric-api.jar", "libs/fabric-loader-0.18.4.jar"]:
    with zipfile.ZipFile(jar) as z:
        for n in z.namelist():
            if n.startswith("META-INF/jars/") and n.endswith(".jar"):
                (Path("nested") / Path(n).name).write_bytes(z.read(n))
cp = os.pathsep.join(["base.jar", "mapped.jar", "libs/*", "nested/*"])
subprocess.run(["javac", "-proc:none", "--release", "21", "-encoding", "UTF-8",
                "-cp", cp, "-d", "classes", *sorted((root/"fork").glob("*.java"))], check=True)

repo = "https://github.com/testmaster7/Exordium-Fork"
with zipfile.ZipFile("base.jar") as base:
    files = {n: base.read(n) for n in base.namelist() if not n.endswith("/")}
def update(name, /, **fields):
    data = json.loads(files[name])
    data.update(fields)
    files[name] = json.dumps(data, indent=2).encode()

meta = json.loads(files["fabric.mod.json"])
update("fabric.mod.json", name="Exordium Fork", version="2.1.1-fork.4+1.21.11",
       authors=["testmaster7", "deiwoh7", *meta["authors"]],
       description="Fork made by testmaster7 & deiwoh7. Press Y for HUD caching and an independent crosshair toggle. https://discord.gg/1989xcpvp • Original Exordium by tr7zw and katietheqt.",
       contact=dict(homepage=repo, sources=repo, issues=repo+"/issues", discord="https://discord.gg/1989xcpvp"),
       depends={"minecraft":"1.21.11", "fabric-api":"*", "fabricloader":">=0.18.4", "java":">=21"})
mixins = json.loads(files["exordium.mixins.json"])
update("exordium.mixins.json", client=mixins["client"]+["CrosshairInvoker","GameRendererMixin","LiveLayerMixin","WalksyHudMixin"],
       compatibilityLevel="JAVA_21")
update("assets/exordium/lang/en_us.json", **{
    "text.exordium.title":"Exordium Fork",
    "key.exordium.settings":"Open Exordium Fork settings",
    "text.exordium.tab.crosshair":"Crosshair",
    "text.exordium.setting.crosshair":"Exordium Crosshair",
    "text.exordium.setting.crosshair.tooltip":"OFF draws the Minecraft crosshair every frame with normal colors. ON caches it with the HUD and may turn it white.",
    "text.exordium.warning":"Before you use Exordium Fork",
    "text.exordium.warning_desc":"This fork uses Exordium 2.1.1. HUD caching can cause visual issues. Press Y to configure it. Report issues to testmaster7. Confirm to hide this message."})
for lang in (root/"upstream/src/main/resources/assets/exordium/lang").glob("*.json"):
    files["assets/exordium/lang/"+lang.name]=lang.read_bytes()
for p in Path("classes").rglob("*.class"):
    files[p.relative_to("classes").as_posix()] = p.read_bytes()
files["COPYING"] = (root/"COPYING").read_bytes()
files["LICENSE.upstream"] = (root/"upstream/LICENSE").read_bytes()
files["NOTICE.txt"] = (root/"NOTICE.txt").read_bytes()
out = Path("exordium-fork-2.1.1-fork.4+1.21.11.jar")
with zipfile.ZipFile(out,"w") as z:
    for name,data in sorted(files.items()):
        z.writestr(zipfile.ZipInfo(name),data,compress_type=zipfile.ZIP_DEFLATED)
print(out.resolve(),hashlib.sha256(out.read_bytes()).hexdigest())

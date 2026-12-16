"""The app (JavaScript) must pick the same texts as cast.py for every possible cast."""
import json, pathlib, shutil, subprocess, sys
from cast import read

if not shutil.which("node"):
    sys.exit("test_app.py needs Node.js (the `node` command) to run the app's JavaScript; nothing was tested.")

app = str(pathlib.Path(__file__).resolve().parent.parent / "assets" / "oracle-app.html")
codes = ["".join(str(6 + (c >> 2 * i & 3)) for i in range(6)) for c in range(4 ** 6)]
js = r'''
const html = require("fs").readFileSync(process.argv[1], "utf8");
const data = html.match(/const DATA = (.*);\n/)[1];
const logic = html.split("//<read>")[1].split("//</read>")[0];
const read = new Function("const DATA = " + data + ";" + logic + "return read;")();
new Function(html.split("<script>")[1].split("</script>")[0]); // whole script parses
const codes = JSON.parse(require("fs").readFileSync(0, "utf8"));
console.log(JSON.stringify(codes.map((c) => read(c).focus.map((f) => [f.hexagram, f.line || null, f.text]))));
'''
out = subprocess.run(["node", "-e", js, app], input=json.dumps(codes), capture_output=True, text=True, check=True).stdout
for code, got in zip(codes, json.loads(out)):
    want = [[f["hexagram"], f.get("line"), f["text"]] for f in read([int(c) for c in code])["focus"]]
    assert got == want, (code, got, want)
print("ok: app matches cast.py on all 4096 casts")

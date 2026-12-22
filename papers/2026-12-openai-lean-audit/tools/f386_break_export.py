"""Plant one fault in a real export: the proof of one theorem in the middle of the file is replaced by the theorem's own type.
Usage: f386_break_export.py <in.ndjson> <out.ndjson>"""
import json, os, sys
a, b = sys.argv[1:]; half = os.path.getsize(a) // 2; pos = 0; done = None
with open(a, "rb") as f, open(b, "wb") as g:
    for l in f:
        pos += len(l)
        if done is None and pos > half and l.startswith(b'{"thm"'):
            o = json.loads(l); t = o["thm"]; done = (t["name"], t["value"], t["type"]); t["value"] = t["type"]
            l = json.dumps(o, separators=(",", ":")).encode() + b"\n"
        g.write(l)
print("planted at theorem with name index", done[0], ": proof", done[1], "replaced by its type", done[2])

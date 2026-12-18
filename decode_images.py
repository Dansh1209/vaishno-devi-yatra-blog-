import base64, pathlib, shutil
root=pathlib.Path(__file__).parent; dist=root/"dist"
if dist.exists(): shutil.rmtree(dist)
dist.mkdir()
for p in root.rglob("*"):
    rel=p.relative_to(root)
    if rel.parts[0] in ("dist","images-b64") or p.is_dir(): continue
    if p.name in ("decode_images.py","vercel.json"): continue
    out=dist/rel; out.parent.mkdir(parents=True,exist_ok=True); shutil.copy(p,out)
for p in (root/"images-b64").rglob("*.b64"):
    rel=p.relative_to(root/"images-b64"); target=dist/str(rel)[:-4]
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(base64.b64decode(p.read_text()))
print("built", sum(1 for _ in dist.rglob("*") if _.is_file()), "files")

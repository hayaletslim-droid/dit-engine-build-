import pathlib

p = pathlib.Path("src/app/src/main/cpp/dit/DitEngine.cpp")
s = p.read_text()


def swap(old, new):
    global s
    assert s.count(old) == 1, "Bulunamadi: " + old
    s = s.replace(old, new)


swap("if (params->vae_tile_size > 0) {",
     "if (params->vae_tile_size > 0 || static_cast<long>(gen.width) * gen.height > 768L * 768L) {")
for axis in ("x", "y"):
    swap(f"tile_size_{axis} = params->vae_tile_size;",
         f"tile_size_{axis} = params->vae_tile_size > 0 ? params->vae_tile_size : 64;")
swap("target_overlap = params->vae_tile_overlap;", "target_overlap = 0.25f;")
p.write_text(s)
print("VAE tiling yamasi uygulandi")

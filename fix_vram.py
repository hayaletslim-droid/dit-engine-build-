import pathlib

p = pathlib.Path("src/app/src/main/cpp/dit/DitEngine.cpp")
s = p.read_text()

anchor = "  if (params->backend && params->backend[0]) sd_params.backend = params->backend;"
addition = (
    '  const char *max_vram = std::getenv("DIT_MAX_VRAM");\n'
    "  if (max_vram && max_vram[0]) sd_params.max_vram = max_vram;\n"
)

assert s.count(anchor) == 1, "anchor not found"
if "DIT_MAX_VRAM" not in s:
    s = s.replace(anchor, addition + anchor, 1)
    p.write_text(s)

print("DIT_MAX_VRAM" in p.read_text())

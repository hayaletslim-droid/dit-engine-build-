import pathlib

p = pathlib.Path("src/app/src/main/cpp/3rdparty/stable-diffusion.cpp/ggml/src/ggml-hexagon/htp/dma-queue.h")
s = p.read_text()

old = """    // Stride overflow - fall back to row-by-row.
    {
"""

new = """    // Stride overflow - fall back to row-by-row.
    if (dma_is_vtcm(q, dptr.dst) && !dma_is_vtcm(q, dptr.src)) {
        const uint8_t * s = (const uint8_t *) dptr.src;
        uint8_t *       d = (uint8_t *)       dptr.dst;
        for (size_t i = 0; i < nrows; i++) {
            memcpy(d + i * dst_stride, s + i * src_stride, row_size);
        }
        return dma_queue_push_single_2d(q, dptr, 0, 0, 0, 0);
    }
    {
"""

assert s.count(old) == 1, "Bulunamadi: " + str(s.count(old))
p.write_text(s.replace(old, new))
print("DMA yamasi uygulandi")

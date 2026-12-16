import taichi
import numpy

@taichi.data_oriented
class Framebuffer:
    def __init__(self, width, height):
        self.width = width
        self.height = height

        self.data = taichi.Vector.field(4, dtype=taichi.f32, shape=(height, width))
        self.packed = taichi.field(dtype=taichi.u32, shape=(height, width))

    def clear(self, color=(0.0, 0.0, 0.0, 1.0)):
        self.clear_kernel(taichi.math.vec4(color[0], color[1], color[2], color[3]))

    def present(self, target):
        self.pack_kernel()
        host_pixels = self.packed.to_numpy()
        numpy.copyto(target[:, :self.width],host_pixels)

    @taichi.kernel
    def clear_kernel(self, color: taichi.types.vector(4, taichi.f32)):
        for y, x in self.data:
            self.data[y, x] = color

    @taichi.kernel
    def pack_kernel(self):
        for y, x in self.data:
            color = taichi.math.clamp(self.data[y, x], 0.0, 1.0)

            r = taichi.cast(color.x * 255.0, taichi.u32)
            g = taichi.cast(color.y * 255.0, taichi.u32)
            b = taichi.cast(color.z * 255.0, taichi.u32)
            a = taichi.cast(color.w * 255.0, taichi.u32)

            self.packed[y, x] = ((a << 24) | (r << 16) | (g << 8) | b)

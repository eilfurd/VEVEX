from mlx import Mlx
import taichi
import numpy

from graphics.framebuffer import Framebuffer

class Application:
    def __init__(self, width, height, title):
        taichi.init(arch=taichi.gpu)

        self.width = width
        self.height = height

        self.mlx = Mlx()
        self.ctx = self.mlx.mlx_init()

        self.window = self.mlx.mlx_new_window(self.ctx, width, height, title)

        self.img = self.mlx.mlx_new_image(self.ctx, width, height)
        buffer, bpp, line_len, endianess = (self.mlx.mlx_get_data_addr(self.img))
        self.pixels = numpy.frombuffer(buffer, dtype=numpy.uint32).reshape(height, line_len // 4)

        self.dirty = True
        self.framebuffer = Framebuffer(width, height)
        self.framebuffer.clear((1.0, 1.0, 1.0, 1.0))
        self.framebuffer.present(self.pixels)
        self.dirty = False

        self.mlx.mlx_loop_hook(self.ctx, self.update, None)
        self.add_hook(33, 0, self.exit)

    def run(self):
        self.mlx.mlx_loop(self.ctx)
        self.mlx.mlx_destroy_image(self.ctx, self.img)
        self.mlx.mlx_destroy_window(self.ctx, self.window)

    def update(self, _param=None):
        if self.dirty:
            self.framebuffer.present(self.pixels)
            self.dirty = False

        self.mlx.mlx_put_image_to_window(self.ctx, self.window, self.img, 0, 0)

    def add_hook(self, event, mask, callback):
        self.mlx.mlx_hook(self.window, event, mask, callback, self)

    def set_loop_hook(self, callback):
        self.mlx.mlx_loop_hook(self.ctx, callback, self)

    def exit(self, _param=None):
        self.mlx.mlx_loop_exit(self.ctx)

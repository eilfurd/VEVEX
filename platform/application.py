from mlx import Mlx
from .graphics.framebuffer import Framebuffer

class Application:
    def __init__(self, width, height, title):
        self.width = width
        self.height = height

        self.mlx = Mlx()
        self.ctx = self.mlx.mlx_init()
        self.window = self.mlx.mlx_new_window(self.ctx, self.width, self.height, title)

        self.framebuffer = Framebuffer(self.mlx, self.ctx, self.width, self.height)
        self.framebuffer.clear(0xFF32A811)

        self.mlx.mlx_loop_hook(self.ctx, self.update, None)
        self.add_hook(33, 0, self.exit)

    def run(self):
        self.mlx.mlx_loop(self.ctx)
        self.framebuffer.destroy(self.mlx, self.ctx)
        self.mlx.mlx_destroy_window(self.ctx, self.window)

    def update(self, _param = None):
        self.mlx.mlx_put_image_to_window(self.ctx, self.window, self.framebuffer.img, 0, 0)

    def add_hook(self, event, mask, callback):
        self.mlx.mlx_hook(self.window, event, mask, callback, self)

    def set_loop_hook(self, callback):
        self.mlx.mlx_loop_hook(self.ctx, callback, self)

    def exit(self, _param = None):
        self.mlx.mlx_loop_exit(self.ctx)

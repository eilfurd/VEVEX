import numpy

class Framebuffer:
    def __init__(self, mlx, ctx, width, height):
        self.width = width
        self.height = height

        self.img = mlx.mlx_new_image(ctx, width, height)

        buffer, bpp, line_len, endianess = mlx.mlx_get_data_addr(self.img)
        self.pixels = numpy.frombuffer(buffer, dtype=numpy.uint32).reshape(height, line_len // 4)

    def clear(self, color=0x00000000):
        self.pixels[:, :] = color

    def set_pixel(self, x, y, color):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.pixels[y, x] = color

    def destroy(self, mlx, ctx):
        mlx.mlx_destroy_image(ctx, self.img)

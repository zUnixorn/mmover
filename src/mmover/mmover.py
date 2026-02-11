import numpy as np

from pynput import mouse
from typing import override

class MMover:
    def __init__(self):
        self.size = np.array([1512, 982])
        self.mouse = mouse.Controller()
        self.mouse_listener = mouse.Listener(on_move=self._on_move)
        self.stop = False
        self.mouse_listener.start()

    def _on_move(self, x: float, y: float, injected: bool):
        if not injected:
            self.stop = True

    def _tick(self):
        pass

    def tick(self) -> bool:
        self._tick()
        return self.stop

class Random(MMover):
    def __init__(self):
        super().__init__()
        self.t = np.array([])
        

    @override
    def _tick(self):
        if self.t.size != 0:
            self.mouse.position = tuple(self.a + self.t[0] * self.b)
            self.t = self.t[1:]
            return

        self.a = np.array(self.mouse.position)
        c = self.size * np.random.rand(2)
        self.b = c - self.a
        l = np.sqrt(np.square(self.b).sum())
        self.t = np.linspace(0, 1, num=int(l))[1:]


class Circle(MMover):
    def __init__(self):
        super().__init__()

        m = self.size / 2
        r = m.min() / 2
        
        self.points = [(-r * np.sin(np.pi / 180 * angle) + m[0], r * np.cos(np.pi / 180 * angle) + m[1]) for angle in range(1, 361)]
        self.i = 0

    @override
    def _tick(self):
        self.mouse.position = self.points[self.i]
        self.i = (self.i + 1) % 360


class Dvd(MMover):
    def __init__(self):
        super().__init__()

    @override
    def _tick(self) -> bool:
        # w = v - 2 * (v * n) * n
        pass

"""Middle-button scrolling: the pointer stays put while the window scrolls."""
import os
import sys
import types
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from monocell import term  # noqa: E402
from monocell.apps import webgfx  # noqa: E402
from monocell.term import Mouse  # noqa: E402
from monocell.wm import WM  # noqa: E402


def packet(buttons=0, dx=0, dy=0, dz=0):
    """One 4-byte IMPS/2 packet: bit1 left, bit2 right, bit4 middle."""
    b0 = 0x08 | buttons
    if dx < 0:
        b0 |= 16
    if dy < 0:
        b0 |= 32
    return bytes([b0, dx & 0xff, dy & 0xff, dz & 0xff])


def make_reader(fine=False):
    r = term.MiceReader.__new__(term.MiceReader)
    r.fd = 0
    r.wheel = True
    r.cols, r.rows = 80, 24
    r.fx, r.fy = 10.0, 10.0
    r.buttons = 0
    r.pending = b''
    r.speed = 0.12
    r.fine = fine
    return r


def read(r, data):
    with mock.patch('monocell.term.os.read', return_value=data):
        return r.read()


class TestMiceReaderMiddle(unittest.TestCase):
    def test_middle_scroll_keeps_the_pointer_where_it_was(self):
        r = make_reader()
        self.assertEqual([e.kind for e in read(r, packet(buttons=4))], ['down'])
        evs = read(r, packet(buttons=4, dy=-10))
        self.assertEqual(len(evs), 1)
        ev = evs[0]
        self.assertEqual((ev.kind, ev.button, ev.x, ev.y), ('drag', 1, 10, 10))
        self.assertAlmostEqual(ev.dy, 0.6)
        self.assertEqual((r.fx, r.fy), (10.0, 10.0))
        for _ in range(5):
            read(r, packet(buttons=4, dy=-10))
        self.assertEqual((r.fx, r.fy), (10.0, 10.0))
        self.assertEqual(r.buttons, 4)
        ups = read(r, packet(buttons=0))
        self.assertEqual([e.kind for e in ups], ['up'])
        self.assertEqual((r.fx, r.fy), (10.0, 10.0))
        # after the release the pointer moves on from the frozen position
        move = read(r, packet(buttons=0, dx=10))[0]
        self.assertEqual(move.kind, 'move')
        self.assertEqual(move.x, 11)
        self.assertAlmostEqual(r.fx, 11.2)

    def test_fine_mode_reports_the_delta_with_frozen_pixels(self):
        r = make_reader(fine=True)
        read(r, packet(buttons=4))
        ev = read(r, packet(buttons=4, dy=-4))[0]
        self.assertEqual((ev.kind, ev.x, ev.y), ('drag', 10.0, 10.0))
        self.assertAlmostEqual(ev.dy, 4 * 0.12 * 0.5)
        self.assertEqual((r.fx, r.fy), (10.0, 10.0))

    def test_normal_drag_still_moves_the_pointer(self):
        r = make_reader()
        read(r, packet(buttons=1))
        ev = read(r, packet(buttons=1, dx=10))[0]
        self.assertEqual(ev.kind, 'drag')
        self.assertEqual(ev.x, 11)
        self.assertAlmostEqual(r.fx, 11.2)


class ScrollWM(WM):
    def __init__(self, win):
        self.w, self.h = 40, 12
        self.term = types.SimpleNamespace(mice=None)
        self.mouse_pos = (-1, -1)
        self.middle_scroll = None
        self.middle_pos = (0, 0)
        self.middle_last = (0, 0)
        self.middle_acc = 0.0
        self.middle_moved = False
        self.tsel = None
        self.last_click = (0, -1, -1, -1)
        self.drag = None
        self.dnd_hold = None
        self.dnd = None
        self.mouse_capture = None
        self.popups = []
        self.bar_y = 11
        self.hover_part = None
        self.dirty = False
        self.win = win
        self.windows = [win]
        self.focus = win
        self._clip = 'paste'
        self.cfg = {}
        self.activated = 0

    def window_at(self, mx, my):
        return self.win

    def part_at(self, win, mx, my):
        return 'content'

    def content_origin(self, win):
        return (win.x + 1, win.y + 1)

    def activate(self, win):
        self.activated += 1
        self.focus = win

    def accepts_paste(self, app):
        return False


class FakeWin:
    def __init__(self):
        self.x, self.y, self.w, self.h = 0, 0, 40, 12
        self.cw, self.ch = 38, 10
        self.closed = False
        self.modal_for = None
        self.app = FakeApp()


class FakeApp:
    def __init__(self):
        self.events = []

    def on_mouse(self, ev):
        self.events.append(ev)
        return True


class TestWMScroll(unittest.TestCase):
    def make(self):
        win = FakeWin()
        return ScrollWM(win), win

    def test_scroll_keeps_the_pointer_and_the_target_cell(self):
        wm, win = self.make()
        wm.handle_mouse(Mouse('down', 15, 5, 1))
        self.assertEqual(wm.mouse_pos, (15, 5))
        self.assertEqual(wm.middle_scroll, win)
        for _ in range(4):
            wm.handle_mouse(Mouse('drag', 15, 5, 1, dy=0.5))
        self.assertEqual(wm.mouse_pos, (15, 5))          # the arrow did not move
        wheels = win.app.events
        self.assertEqual([e.kind for e in wheels], ['wheeldown', 'wheeldown'])
        self.assertEqual({(e.x, e.y) for e in wheels}, {(14, 4)})
        wm.handle_mouse(Mouse('up', 15, 5, 1))
        self.assertIsNone(wm.middle_scroll)
        self.assertEqual(wm.mouse_pos, (15, 5))
        self.assertEqual(wm.activated, 0)

    def test_moving_drag_without_delta_still_scrolls_at_the_start(self):
        wm, win = self.make()
        wm.handle_mouse(Mouse('down', 12, 4, 1))
        wm.handle_mouse(Mouse('drag', 12, 6, 1))
        self.assertEqual(wm.mouse_pos, (12, 4))
        self.assertEqual([(e.kind, e.x, e.y) for e in win.app.events],
                         [('wheeldown', 11, 3), ('wheeldown', 11, 3)])
        wm.handle_mouse(Mouse('drag', 12, 5, 1))
        self.assertEqual(win.app.events[-1].kind, 'wheelup')
        self.assertEqual(wm.mouse_pos, (12, 4))
        wm.handle_mouse(Mouse('up', 12, 5, 1))
        self.assertEqual(wm.mouse_pos, (12, 4))

    def test_plain_middle_click_uses_the_start_position(self):
        wm, win = self.make()
        wm.handle_mouse(Mouse('down', 10, 3, 1))
        wm.handle_mouse(Mouse('up', 10, 3, 1, clicks=1))
        self.assertEqual([(e.kind, e.button, e.x, e.y) for e in win.app.events],
                         [('down', 1, 9, 2), ('up', 1, 9, 2)])


class FakePage:
    def __init__(self):
        self.wheels = []
        self.css = (1280, 720)

    def css_size(self):
        return self.css

    def wheel(self, x, y, d):
        self.wheels.append((x, y, d))


class TestWebGfxMiddle(unittest.TestCase):
    def make(self):
        g = webgfx.WebGfx.__new__(webgfx.WebGfx)
        g.wm = types.SimpleNamespace(term=types.SimpleNamespace(w=113, h=48))
        g.sess = types.SimpleNamespace(screen=(1024, 768))
        g.page = FakePage()
        g.zoom = 1.0
        g.middle = None
        g.px = g.py = 0.0
        g.drawn_ptr = None
        g.buttons = 0
        g.addr = None
        g.moves = []
        g.move_pointer = lambda x, y: (g.moves.append((x, y)) or (x, y))
        return g

    def test_middle_scroll_keeps_the_arrow_and_wheel_target(self):
        g = self.make()
        term = g.wm.term
        g.on_mouse(Mouse('down', 56.5, 24, 1))
        self.assertEqual(len(g.moves), 1)
        self.assertEqual(g.middle[2:], [512.0, 384.0])
        # the frozen reader does not move the cell, only sends the delta
        g.on_mouse(Mouse('drag', 56.5, 24, 1, dy=-0.5))
        self.assertEqual(len(g.moves), 1)                   # arrow did not move
        self.assertEqual(len(g.page.wheels), 1)
        x, y, d = g.page.wheels[0]
        self.assertEqual((round(x), round(y)), (512, 384))
        self.assertEqual(d, -40.0)
        g.on_mouse(Mouse('up', 56.5, 24, 1))
        self.assertIsNone(g.middle)
        self.assertEqual(len(g.moves), 1)

    def test_moving_drag_without_delta_scrolls_at_the_start(self):
        g = self.make()
        g.on_mouse(Mouse('down', 56.5, 24, 1))
        g.on_mouse(Mouse('drag', 56.5, 26, 1))
        self.assertEqual(len(g.moves), 1)
        self.assertTrue(g.page.wheels)
        x, y, d = g.page.wheels[0]
        self.assertEqual((round(x), round(y)), (512, 384))
        self.assertGreater(d, 0)
        g.on_mouse(Mouse('up', 56.5, 26, 1))
        self.assertIsNone(g.middle)


if __name__ == '__main__':
    unittest.main()

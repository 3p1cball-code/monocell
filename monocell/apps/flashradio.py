"""Flash Radio: native live player. Only playback connects to the audio stream."""
import json
import os
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from ..app import App
from ..audio import AudioPlayer, Spectrum
from ..util import fit
from ..widgets import button, hbar
from .music import fmt_t

BASE = os.getenv('FLASH_RADIO_URL', 'http://vega.fritz.box:6868').rstrip('/')


def api(path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = Request(BASE + '/api/' + path, data=data, headers={'Content-Type': 'application/json'})
    try:
        with urlopen(req, timeout=5) as response:
            return json.load(response)
    except HTTPError as exc:
        if exc.code in (400, 409):
            raise ValueError(json.load(exc).get('error', str(exc))) from exc
        raise


class FlashRadio(App):
    name = 'flashradio'
    title = 'Flash Radio'
    icon = ')))'
    size = (76, 24)
    min_size = (48, 18)
    single = True

    def __init__(self, wm, win, **kw):
        super().__init__(wm, win)
        self.state = {}
        self.genres = []
        self.choice = None
        self.error = ''
        self.busy = False
        self.listening = False
        self.retry = 0
        self.stamp = 0
        self.spec = Spectrum(20)
        self.levels = [0.] * 20
        self.player = AudioPlayer(wm, self, on_end=self.ended, on_error=self.ended)
        self.fetch()
        self.every(3, self.fetch)
        self.every(.125, self.tick)

    def fetch(self, action='state'):
        if self.busy:
            if action != 'state':
                self.wm.toast('Radio aktualisiert gerade. Bitte erneut versuchen.')
            return
        self.busy = True
        selected = self.choice

        def work():
            genres = self.genres or [g['name'] for g in api('genres')]
            if action == 'genre':
                settings = api('state')['settings']
                settings['genre'] = selected
                state = api('settings', settings)
            elif action == 'skip':
                state = api('skip', {})
            else:
                state = api('state')
            return genres, state

        def done(result):
            self.genres, self.state = result
            self.stamp = time.monotonic()
            self.busy = False
            self.error = ''
            if self.choice == self.state['settings']['genre']:
                self.choice = None
            self.invalidate()

        def failed(exc):
            self.busy = False
            self.error = str(exc)
            self.invalidate()
        self.thread(work, done, failed)

    def ended(self, msg=''):
        if msg:
            self.wm.toast(msg, 'red')
        self.retry = time.monotonic() + 5
        self.invalidate()

    def connect(self):
        if not self.player.play(BASE + '/stream.mp3'):
            self.wm.toast(self.player.error, 'red')
            self.listening = False
        self.invalidate()

    def tick(self):
        if self.player.playing:
            self.levels = self.player.levels(self.spec)
            self.invalidate()
        elif self.listening and time.monotonic() >= self.retry:
            self.connect()

    def on_close(self):
        self.listening = False
        self.player.stop()
        return True

    def proc_info(self):
        return 'live' if self.player.playing else ''

    def on_click(self, key, ev):
        if key == 'play':
            self.listening = not self.listening
            if self.listening:
                self.connect()
            else:
                self.player.stop()
                self.levels = [0.] * 20
        elif key in ('+', '-'):
            self.player.volume = min(1., max(0., round(self.player.volume + (.1 if key == '+' else -.1), 1)))
        elif key in ('left', 'right') and self.genres:
            current = self.choice or self.state['settings']['genre']
            i = self.genres.index(current) if current in self.genres else 0
            self.choice = self.genres[(i + (1 if key == 'right' else -1)) % len(self.genres)]
        elif key == 'apply' and self.choice:
            self.fetch('genre')
        elif key == 'skip' and self.state.get('current'):
            self.fetch('skip')
        self.invalidate()

    def on_key(self, ev):
        action = {' ': 'play', 'n': 'skip', 'enter': 'apply', 'left': 'left',
                  'right': 'right', '+': '+', '-': '-', '=': '+'}.get(ev.key)
        if not action:
            return False
        self.on_click(action, ev)
        return True

    def draw(self, cv, focused):
        th, w, h = self.th, cv.w, cv.h
        s = self.state
        cur = s.get('current') or {}
        active = s.get('settings', {}).get('genre', '')
        queue = s.get('queue', [])
        status = 'LIVE' if self.player.playing else 'RECONNECT' if self.listening else 'STOP'
        cv.fill(0, 0, w, 1, th.c('on_accent', 'accent'))
        cv.put(1, 0, '))) FLASH RADIO  /  BERLIN', th.c('on_accent', 'accent', 1))
        cv.put(w-12, 0, status.rjust(10), th.c('on_accent', 'accent'))
        cv.put(2, 2, fit(cur.get('title') or active or 'Verbinde mit VEGA ...', w-4), th.c('bright', 'win', 1))
        info = cur.get('genre') or ('Leertaste startet den Sender' if not s.get('on') else s.get('status', ''))
        if cur.get('bpm'):
            info += '  /  %s BPM' % cur['bpm']
        cv.put(2, 3, fit(info, w-4), th.c('accent2', 'win'))
        rows = min(8, h-16)
        cv.fill(2, 5, w-4, rows, th.c('dim', 'raised'))
        for i, level in enumerate(self.levels):
            a, b = 2+i*(w-4)//20, 2+(i+1)*(w-4)//20
            for j in range(min(rows, int(level*rows+.5))):
                cv.fill(a, 4+rows-j, b-a-1, 1, th.c('win', 'accent2' if j*4 >= rows*3 else 'accent'))
        y = 5+rows
        dur = cur.get('duration', 0)
        lag = s.get('lag', 0) if self.listening else 0
        pos = max(0, min(dur, cur.get('position', 0) + time.monotonic()-self.stamp-lag))
        cv.put(2, y, fmt_t(pos), th.c('text', 'win'))
        hbar(cv, 9, y, w-18, pos/dur if dur else 0, th, bg='field')
        cv.put(w-7, y, fmt_t(dur), th.c('dim', 'win'))
        button(self, cv, 2, y+2, 'Stop' if self.listening else 'Play', 'play', primary=True)
        button(self, cv, 10, y+2, 'Weiter', 'skip', enabled=bool(cur and any(t['status']=='bereit' for t in queue)))
        button(self, cv, w-19, y+2, '-', '-')
        cv.put(w-14, y+2, 'Vol %3d%%' % round(self.player.volume*100), th.c('text', 'win'))
        button(self, cv, w-5, y+2, '+', '+')
        button(self, cv, 2, y+4, '<', 'left')
        cv.put(6, y+4, fit(self.choice or active, w-21), th.c('accent' if self.choice else 'text', 'win'))
        button(self, cv, w-15, y+4, '>', 'right')
        button(self, cv, w-11, y+4, 'Setzen', 'apply', enabled=bool(self.choice))
        cv.put(2, y+6, fit('DANACH  /  %s Hoerer' % s.get('listeners', 0), w-4), th.c('accent', 'win'))
        for i, t in enumerate(queue[:h-y-9]):
            detail = fmt_t(t['duration']) if t['status']=='bereit' else t['status']
            cv.put(2, y+7+i, fit(t['title'] or t['genre'], w-18) + fit(detail, 14, 'right'), th.c('text','win'))
        line = self.error or s.get('error') or s.get('news') or s.get('status') or 'VEGA ...'
        cv.put(2, h-2, fit(line, w-4), th.c('dim', 'win'))
        cv.put(0, h-1, fit(' Space Play/Stop  N Weiter  <> Genre  Enter OK  +/- Vol', w), th.c('text', 'raised'))


APP = FlashRadio

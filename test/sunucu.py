# -*- coding: utf-8 -*-
"""Kapılar için küçük yerel sunucu. Canlıdaki gibi klasör adresi anasayfa.html açar."""
import functools, http.server, os, pathlib

KOK = str(pathlib.Path(__file__).resolve().parent.parent / 'onizleme')


class H(http.server.SimpleHTTPRequestHandler):
    def send_head(self):
        yol = self.path.split('?')[0].split('#')[0]
        if yol.endswith('/'):
            self.path = yol + 'anasayfa.html'
        return super().send_head()

    def log_message(self, *a):
        pass


http.server.ThreadingHTTPServer(('127.0.0.1', 8765), functools.partial(H, directory=KOK)).serve_forever()

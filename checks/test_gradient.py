import unittest
from checks.support import accepts


class Gradient(unittest.TestCase):
    def test_baseline_and_motion(self):
        css = b'body {}\n'
        extra = (b'body {background:linear-gradient(white,silver)}\n'
                 b'@media (prefers-reduced-motion: no-preference){body{animation: drift 4s}}\n'
                 b'@keyframes drift {to {background-position:100%}}\n')
        self.assertTrue(accepts("gradient", css, css + extra))
        for bad in (css, b'changed' + extra, css + extra.replace(b'4s', b'4s infinite'),
                    css + extra.replace(b'no-preference', b'reduce'), css + extra.rstrip()):
            self.assertFalse(accepts("gradient", css, bad))
        for token in (b'@import "remote";', b'</style>', b'url(remote)', b'x'*4097, b'/*'):
            self.assertFalse(accepts("gradient", css, css + extra + token + b'\n'))

import unittest
from checks.support import accepts


class ReducedMotion(unittest.TestCase):
    def test_only_link_transition_override(self):
        base = b"a { transition: color .5s ease-in-out; }\n"
        rule = b"@media (prefers-reduced-motion: reduce) { a { transition: none; } }\n"
        self.assertTrue(accepts("reduced_motion", base, base + rule))
        for candidate in (base, rule, base + rule.replace(b": reduce", b": no-preference"),
                          base + rule.replace(b"a {", b"nav a {"),
                          base + rule.replace(b"none;", b"none; color: red;"),
                          base + rule + b"a:focus { outline: none; }"):
            self.assertFalse(accepts("reduced_motion", base, candidate))

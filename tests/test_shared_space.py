"""
The shared table of `tests/shared_space.py` is the one rung 2 builds.

If this fails, no other module's masks can be trusted: every `Space()` of the suite
is a copy of the first.
"""

import unittest

from rung2 import engine2
from tests import shared_space


class TestTheSharedSpace(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.long_way = object.__new__(engine2.Space)
        shared_space.build(cls.long_way)

    def test_the_suite_shares_it(self):
        self.assertIs(engine2.Space.__init__, shared_space._init)
        self.assertIsNot(shared_space.build, shared_space._init)

    def test_the_copy_is_the_table_rung_2_builds(self):
        """Every attribute, so that one added to `Space` cannot be left out."""
        engine2.Space()
        copy = engine2.Space()
        self.assertEqual(vars(copy), vars(self.long_way))
        self.assertEqual(copy.n, 134_400)

    def test_what_one_caller_writes_does_not_reach_the_next(self):
        spoiled = engine2.Space()
        attribute = next(iter(spoiled.mask))
        value = next(iter(spoiled.mask[attribute]))
        spoiled.mask[attribute][value] = 0
        del spoiled.mask[next(a for a in spoiled.mask if a != attribute)]
        spoiled.n = 0
        self.assertEqual(vars(engine2.Space()), vars(self.long_way))


if __name__ == "__main__":
    unittest.main()

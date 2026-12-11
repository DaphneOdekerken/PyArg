import unittest

from py_arg.abstract_argumentation_classes.abstract_argumentation_framework import AbstractArgumentationFramework
from py_arg.abstract_argumentation_classes.argument import Argument
from py_arg.abstract_argumentation_classes.defeat import Defeat
from py_arg.algorithms.semantics.get_preferred_extensions import get_preferred_extensions


class TestAFPreferredSemantics(unittest.TestCase):
    def test_af_preferred_semantics(self):
        a = Argument('a')
        b = Argument('b')
        c = Argument('c')
        d = Argument('d')
        e = Argument('e')
        arguments = [a, b, c, d, e]
        defeats = [Defeat(a, b), Defeat(b, a), Defeat(b, c), Defeat(c, d), Defeat(d, e), Defeat(e, e)]
        af = AbstractArgumentationFramework('af', arguments, defeats)
        pes = get_preferred_extensions(af)
        self.assertEqual(pes, {frozenset({a, c}), frozenset({b, d})})

    def test_af_preferred_semantics_without_defeats(self):
        arguments = [Argument('a' + str(i)) for i in range(40)]
        af = AbstractArgumentationFramework('af', arguments, [])
        pes = get_preferred_extensions(af)
        self.assertEqual(pes, {frozenset(arguments)})

    def test_af_preferred_semantics_odd_cycle(self):
        arguments = [Argument('a' + str(i)) for i in range(40)]
        defeats = [Defeat(arguments[0], arguments[1]), Defeat(arguments[1], arguments[2]),
                   Defeat(arguments[2], arguments[0])] + [Defeat(arguments[0], argument) for argument in arguments[3:]]
        af = AbstractArgumentationFramework('af', arguments, defeats)
        pes = get_preferred_extensions(af)
        self.assertEqual(pes, {frozenset()})

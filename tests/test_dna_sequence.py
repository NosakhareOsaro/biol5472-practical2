import pytest
from practical_2.srp import DNASequence


def test_init():
    seq = DNASequence("ACGTacgt")
    assert seq.sequence == "ACGTACGT"

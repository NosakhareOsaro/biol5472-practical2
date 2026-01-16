import os
from practical_2.srp import DNASequence, DNAAnalyzer, DNAFileWriter

def test_dna_sequence_is_uppercase():
    dna = DNASequence("acgt")
    assert dna.sequence == "ACGT"

def test_is_valid_returns_true_for_valid_sequence():
    dna = DNASequence("ACGTACGT")
    analyzer = DNAAnalyzer(dna)
    assert analyzer.is_valid() is True

def test_is_valid_returns_false_for_invalid_sequence():
    dna = DNASequence("ACGTBX")
    analyzer = DNAAnalyzer(dna)
    assert analyzer.is_valid() is False

def test_gc_content_calculation():
    dna = DNASequence("GGCCAA")
    analyzer = DNAAnalyzer(dna)
    assert analyzer.gc_content() == 4 / 6

def test_save_to_file(tmp_path):
    dna = DNASequence("ACGT")
    writer = DNAFileWriter()

    file_path = tmp_path / "dna.txt"
    writer.save_to_file(dna, file_path)

    with open(file_path, "r") as f:
        content = f.read()

    assert content == "ACGT"


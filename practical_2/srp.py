"""class DNASequence:
    def __init__(self, sequence: str):
        self.sequence = sequence.upper()

    def is_valid(self) -> bool:
        return all(base in "ACGT" for base in self.sequence)

    def gc_content(self) -> float:
        gc_count = sum(1 for base in self.sequence if base in "GC")
        return gc_count / len(self.sequence)

    def save_to_file(self, filename: str):
        with open(filename, "w") as f:
            f.write(self.sequence)"""


class DNASequence:
    def __init__(self, sequence: str):
        self.sequence = sequence.upper()

class DNAAnalyzer:
    def __init__(self, dna_sequence: DNASequence):
        self.dna_sequence = dna_sequence

    def is_valid(self) -> bool:
        return all(base in "ACGT" for base in self.dna_sequence.sequence)

    def gc_content(self) -> float:
        sequence = self.dna_sequence.sequence
        gc_count = sum(1 for base in sequence if base in "GC")
        return gc_count / len(sequence)

class DNAFileWriter:
    def save_to_file(self, dna_sequence: DNASequence, filename: str):
        with open(filename, "w") as f:
            f.write(dna_sequence.sequence)



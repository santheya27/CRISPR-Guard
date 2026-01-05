def gc_content(seq):
    return round((seq.count("G") + seq.count("C")) / len(seq) * 100, 2)

def get_seed_region(seq, seed_length=8):
    return seq[-seed_length:]

def has_repetitive_motif(seq, k=3):
    for i in range(len(seq) - k):
        motif = seq[i:i+k]
        if seq.count(motif) > 2:
            return True
    return False

def analyze_sequence(seq):
    return {
        "gc_content": gc_content(seq),
        "seed_region": get_seed_region(seq),
        "repetitive_motif": has_repetitive_motif(seq)
    }

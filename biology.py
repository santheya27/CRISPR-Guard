def check_pam(pam="NGG"):
    return pam == "NGG"

def seed_gc_risk(seed):
    gc = (seed.count("G") + seed.count("C")) / len(seed)
    return gc > 0.6

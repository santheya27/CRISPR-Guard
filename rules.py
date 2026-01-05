def assess_off_target_risk(features):
    score = 0
    gc = features["gc_content"]
    repetitive = features["repetitive_motif"]

    if gc > 65:
        score += 2
    if gc > 75:
        score += 1
    if repetitive and gc >= 50:
        score += 2

    if score >= 4:
        return "HIGH", score
    elif score >= 2:
        return "MEDIUM", score
    else:
        return "LOW", score

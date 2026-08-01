def calculate_score(matched, missing):

    total = len(matched) + len(missing)

    if total == 0:
        return 0

    score = (len(matched) / total) * 100

    return round(score, 2)
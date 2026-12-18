# Historical Compass — figure scoring matrix v1 (2026-12-17)
# Scale per question, from the figure's documented record:
#   +2 strongly agree, +1 agree, 0 neutral/mixed/no clear record, -1 disagree, -2 strongly disagree
# Question order (1-30):
#  Econ 1-6: guarantee necessities / markets>planning / control big business / unions /
#            redistribute wealth / state owns key industries
#  Social 7-12: free speech / equal rights / tradition&religion guide / harsh punishment /
#            private life own business / hierarchy
#  Env 13-17: protect nature even if slows business / protected parks / industry>environment /
#            local control of land&resources / resources for human&national use
#  Gov 18-23: strong leader in crisis / elections&rule of law first / decentralise power /
#            pre-emptive state restriction / trust democracy / unified state over dissent
#  World 24-30: my country first / alliances&cooperation / war justified / avoid foreign wars /
#            free trade / welcome immigrants / right to rule other peoples

FIGURES = {
 # name: [Q1..Q30]
 "Karl Marx":            [ 2,-2, 2, 2, 2, 2,  -1, 1,-2, 0, 1,-2,   0, 0, 1, 1, 1,   1,-1, 1, 0, 1, 0,  -2, 1, 0, 0, 1, 1,-1],
 "Vladimir Lenin":       [ 2,-2, 2, 1, 2, 2,  -2, 1,-2, 1,-1,-1,  -1, 0, 2,-1, 2,   2,-2,-2, 2,-1, 2,  -1, 1, 1,-1, 0, 0,-1],
 "Joseph Stalin":        [ 1,-2, 2,-1, 1, 2,  -2, 0, 1, 2,-2, 2,  -1, 0, 2,-2, 2,   2,-2,-2, 2,-2, 2,   1,-1, 2,-1,-2,-1, 1],
 "Mao Zedong":           [ 2,-2, 2, 1, 2, 2,  -2, 1,-2, 2,-2,-1,  -2,-1, 2, 0, 2,   2,-2,-1, 2,-1, 1,   1, 0, 2,-1,-2, 0,-1],
 "Fidel Castro":         [ 2,-2, 2, 0, 2, 2,  -2, 1,-1, 1,-1, 0,   1, 1, 0,-1, 1,   2,-2,-2, 2,-2, 2,   1, 1, 1,-1,-1, 0,-1],
 "Hugo Chavez":          [ 2,-1, 2, 1, 2, 2,  -1, 1, 0, 1,-1,-1,   0, 0, 1, 1, 1,   2,-1,-1, 1, 1, 1,   1, 1, 0, 0,-1, 1,-1],
 "Adolf Hitler":         [ 0,-1,-1,-2,-1, 1,  -2,-2, 1, 2,-2, 2,   1, 1, 1,-2, 2,   2,-2,-2, 2,-2, 2,   2,-2, 2,-2,-2,-2, 2],
 "Benito Mussolini":     [ 1,-1, 1,-2,-1, 1,  -2,-1, 2, 2,-2, 2,   0, 0, 2,-2, 2,   2,-2,-2, 2,-2, 2,   2,-1, 2,-2,-1,-1, 2],
 "Napoleon Bonaparte":   [ 0, 1, 0,-1,-1, 0,  -1,-1, 1, 1,-1, 1,   0, 0, 1,-2, 1,   2,-2,-2, 2,-2, 2,   2,-1, 2,-2,-1, 0, 2],
 "Otto von Bismarck":    [ 1, 1, 0,-1,-1, 1,  -1,-1, 2, 1,-1, 2,   0, 0, 1,-1, 1,   1,-1,-1, 1,-2, 1,   2, 1, 1, 0, 0,-1, 1],
 "Mustafa Kemal Ataturk":[ 1, 0, 1,-1, 0, 2,  -1, 1,-2, 1, 0, 0,   0, 0, 2,-2, 1,   2,-1,-2, 1,-1, 2,   2, 1, 0, 1, 0,-1,-1],
 "Lee Kuan Yew":         [ 1, 1, 1,-1, 0, 1,  -1, 1, 1, 2,-1, 1,   1, 1, 0,-2, 1,   2,-1,-2, 2,-1, 2,   1, 2, 1, 0, 2, 1,-1],
 "Deng Xiaoping":        [ 0, 1, 0,-1,-1, 1,  -2, 0, 0, 1,-1, 1,  -1, 0, 2,-1, 2,   2,-2,-1, 2,-2, 2,   1, 1, 1, 0, 2, 0,-1],
 "Clement Attlee":       [ 2,-1, 1, 2, 2, 2,   2, 1, 0, 0, 1,-1,   1, 2, 0, 0, 0,  -1, 2, 0,-1, 2,-1,   0, 2, 1,-1, 1, 0,-1],
 "Franklin D. Roosevelt":[ 2, 0, 1, 2, 1, 1,   1, 0, 0, 0, 1,-1,   2, 1,-1, 0, 0,   1, 1, 0, 1, 2,-1,   0, 2, 1,-1, 1,-1,-1],
 "Indira Gandhi":        [ 2,-1, 2, 0, 2, 2,  -1, 1, 0, 1,-1, 0,   1, 1, 1, 0, 1,   2,-1,-1, 2, 0, 1,   1, 1, 1, 0,-1, 0,-1],
 "Nelson Mandela":       [ 2, 0, 1, 2, 1, 0,   2, 2,-1,-1, 1,-2,   1, 1, 0, 1, 0,  -2, 2, 1,-2, 2,-2,   0, 2, 0, 1, 1, 1,-2],
 "Pierre Trudeau":       [ 1, 0, 1, 1, 1, 1,   2, 2,-1,-1, 2,-1,   1, 1, 0,-1, 0,   1, 1,-2, 1, 2,-1,   0, 2, 0, 1, 1, 2,-1],
 "Abraham Lincoln":      [ 0, 1, 0, 1, 0, 0,   0, 1, 1, 0, 0,-1,   0, 1, 1, 0, 1,   1, 1,-1, 1, 2,-1,   1, 0, 1, 1,-1, 1,-1],
 "Theodore Roosevelt":   [ 1, 0, 2, 1, 0, 0,   1, 0, 1, 1, 0, 0,   2, 2,-1, 0, 1,   1, 1, 0, 0, 2,-1,   2, 1, 2,-2, 0,-1, 2],
 "Winston Churchill":    [ 0, 2, 0,-1,-1,-1,   1,-1, 2, 1, 0, 1,   0, 0, 1,-1, 1,   1, 1,-1, 1, 1, 0,   2, 2, 2,-2, 1,-1, 2],
 "John A. Macdonald":    [ 0, 1, 0,-1,-1, 1,   0,-2, 2, 1,-1, 1,   0, 1, 1,-1, 2,   1, 0,-2, 1, 0, 1,   1, 1, 1, 0,-2,-1, 1],
 "Margaret Thatcher":    [-1, 2, 1,-2,-2,-2,   1, 0, 2, 2, 0, 1,   1, 0, 1,-1, 1,   1, 1,-2, 1, 1, 0,   2, 1, 2,-1, 2,-1, 0],
 "Ronald Reagan":        [-1, 2,-1,-2,-2,-2,   1, 0, 2, 1, 0, 1,  -1,-1, 2, 1, 1,   1, 1, 1, 0, 2,-1,   2, 1, 1,-1, 2, 1,-1],
 "Thomas Jefferson":     [-1, 1, 1, 0, 0,-2,   2, 0,-1,-1, 2,-1,   0, 0, 0, 2, 0,  -2, 1, 2,-1, 2,-2,   1, 0,-1, 2, 1, 1, 0],
 "Mahatma Gandhi":       [ 1,-1, 1, 1, 1,-1,   1, 1, 1,-2, 1,-1,   2, 0,-2, 2,-1,  -2, 1, 2,-2, 2,-2,  -1, 1,-2, 2,-1, 1,-2],
 "Martin Luther King Jr.":[ 2,-1, 1, 2, 2, 1,   2, 2, 0,-1, 1,-2,   0, 0,-1, 1,-1,  -2, 2, 0,-2, 2,-2,  -1, 1,-2, 1, 0, 1,-2],
}

CATS = {
 "Economics":            range(0, 6),
 "Social & Rights":      range(6, 12),
 "Environment & Land":   range(12, 17),
 "Government & Authority": range(17, 23),
 "World & Nation":       range(23, 30),
}

def cat_dist(a, b, idxs):
    return sum(abs(a[i] - b[i]) for i in idxs)

def match_pct(dist, n):
    # max possible distance per question is 4
    return round(100 * (1 - dist / (4 * n)))

def evaluate(profile, label):
    print(f"\n=== {label} ===")
    overall = []
    for name, scores in FIGURES.items():
        per_cat = {}
        for cat, idxs in CATS.items():
            idxs = list(idxs)
            per_cat[cat] = match_pct(cat_dist(profile, scores, idxs), len(idxs))
        overall_pct = round(sum(per_cat.values()) / len(per_cat))
        overall.append((overall_pct, name, per_cat))
    overall.sort(reverse=True)
    for cat in CATS:
        best = max(FIGURES.items(), key=lambda kv: -cat_dist(profile, kv[1], list(CATS[cat])))
        idxs = list(CATS[cat])
        print(f"  {cat}: {best[0]} ({match_pct(cat_dist(profile, best[1], idxs), len(idxs))}%)")
    print("  Overall top 3: " + ", ".join(f"{n} ({p}%)" for p, n, _ in overall[:3]))

PROFILES = {
 "Free-market conservative": [-2, 2, 0,-1,-2,-2,   1, 0, 2, 2, 0, 1,  -1,-1, 2, 0, 1,   1, 1, 0, 1, 1, 0,   2, 1, 2,-1, 2,-1, 0],
 "Democratic socialist":     [ 2,-1, 1, 2, 2, 1,   2, 2,-1,-1, 2,-2,   2, 1,-1, 1,-1,  -2, 2, 0,-2, 2,-2,  -1, 2,-1, 1, 0, 2,-2],
 "Authoritarian nationalist":[ 0, 0, 1,-2,-1, 1,  -2,-1, 2, 2,-2, 2,   0, 0, 2,-2, 2,   2,-2,-2, 2,-2, 2,   2,-1, 2,-2,-1,-2, 2],
 "Libertarian-leaning":      [-2, 2, 1, 0,-2,-2,   2, 1,-1, 0, 2,-2,   0,-1, 1, 2, 0,  -2, 1, 2,-2, 1,-2,   0, 0,-1, 2, 2, 1,-2],
 "Green communitarian":      [ 2,-1, 1, 1, 1, 0,   1, 2, 0,-2, 1,-2,   2, 2,-2, 2,-2,  -2, 2, 2,-2, 2,-2,  -1, 2,-2, 1,-1, 1,-2],
}

if __name__ == "__main__":
    import csv, pathlib
    out = pathlib.Path(__file__).with_name("figure_scores.csv")
    with out.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Figure"] + [f"Q{i}" for i in range(1, 31)])
        for name, scores in FIGURES.items():
            assert len(scores) == 30, name
            w.writerow([name] + scores)
    print(f"Scored {len(FIGURES)} figures x 30 questions -> {out}")
    for label, prof in PROFILES.items():
        assert len(prof) == 30, label
        evaluate(prof, label)

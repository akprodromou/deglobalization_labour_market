"""
Tier 3 of the fallback chain (brief Section 4): for profiles with no
skills AND no resolvable occupation, use sector tags and highest degree as
a "weak prior" -- explicitly lower-confidence than Tier 2's ESCO-grounded
imputation, per the brief's own confidence label ("Weak: sector and
education proxy").

The brief specifies the INPUTS (sectors, highest_degree) but not the
mechanism, since there is no official sector-to-skills table the way
ESCO provides an occupation-to-skills one. This builds an EMPIRICAL prior
instead: the skills most commonly self-reported by TIER 1 profiles (real,
non-empty skills only -- never Tier 2/3 profiles, to avoid building an
inference on top of another inference) that share the profile's sector
and/or degree.

Three bucket granularities, from most to least specific:
  1. (sector, highest_degree) -- used for a sector when it holds data
  2. (sector,) alone          -- when the profile has no degree, or no Tier 1
                                 profile shares its (sector, degree)
  3. (highest_degree,) alone  -- only when NONE of the profile's sectors has
                                 any Tier 1 data (or it has no sectors)
A profile's `sectors` field is a list; matches across all of its sectors
are combined.

No minimum bucket size is enforced by default. Every result reports
`bucket_size` (the number of Tier 1 profiles behind it), so the low
confidence of the prior is recorded per profile and can be filtered on
downstream. `min_bucket_size` can be raised if a larger pull makes a
threshold meaningful.

Note: whether a profile IS Tier 3 is decided by the fields it has (see
assign_data_completeness_tier.py), not by whether this prior returns
skills. An empty result here means "Tier 3, no usable prior".
"""

from collections import Counter

TOP_N_SKILLS = 10  # how many skills to return per profile
MISSING = {"", "--", "-", "none", "null", "n/a", "na"}


def skill_key(item):
    """Skills may be plain strings or dicts (uri/label). Return a hashable key."""
    if isinstance(item, dict):
        return item.get("uri") or item.get("id") or item.get("label") or item.get("name")
    return item


def clean_degree(degree):
    if degree is None:
        return None
    d = str(degree).strip()
    return None if d.lower() in MISSING else d


def clean_sectors(sectors):
    if not isinstance(sectors, list):
        return []
    return [s for s in sectors if isinstance(s, str) and s.strip().lower() not in MISSING]


class SectorDegreePrior:
    def __init__(self, min_bucket_size: int = 1):
        self.min_bucket_size = min_bucket_size
        self.sector_degree_buckets = {}  # (sector, degree) -> Counter(skill)
        self.sector_only_buckets = {}    # sector -> Counter(skill)
        self.degree_only_buckets = {}    # degree -> Counter(skill)
        self.sector_degree_counts = {}
        self.sector_only_counts = {}
        self.degree_only_counts = {}

    def fit(self, tier1_profiles: list):
        """tier1_profiles: profiles with a real, non-empty `skills` list only."""
        for profile in tier1_profiles:
            skills = [k for k in (skill_key(s) for s in (profile.get("skills") or [])) if k]
            if not skills:
                continue
            sectors = clean_sectors(profile.get("sectors"))
            degree = clean_degree(profile.get("highest_degree"))

            if degree:
                self.degree_only_buckets.setdefault(degree, Counter()).update(skills)
                self.degree_only_counts[degree] = self.degree_only_counts.get(degree, 0) + 1

            for sector in sectors:
                self.sector_only_buckets.setdefault(sector, Counter()).update(skills)
                self.sector_only_counts[sector] = self.sector_only_counts.get(sector, 0) + 1
                if degree:
                    key = (sector, degree)
                    self.sector_degree_buckets.setdefault(key, Counter()).update(skills)
                    self.sector_degree_counts[key] = self.sector_degree_counts.get(key, 0) + 1
        return self

    def get_default_skills(self, sectors: list, highest_degree: str = None,
                           top_n: int = TOP_N_SKILLS) -> dict:
        """
        Returns {"skills": [...], "bucket_type": "sector_degree" | "sector_only" |
        "mixed" | "degree_only" | None, "bucket_size": int, "sectors_used": [...]}
        """
        empty = {"skills": [], "bucket_type": None, "bucket_size": 0, "sectors_used": []}
        sectors = clean_sectors(sectors)
        degree = clean_degree(highest_degree)
        m = self.min_bucket_size

        combined = Counter()
        types_used = set()
        sectors_used = []
        total = 0

        for sector in sectors:
            key = (sector, degree) if degree else None
            if key and self.sector_degree_counts.get(key, 0) >= m:
                combined.update(self.sector_degree_buckets[key])
                types_used.add("sector_degree")
                total += self.sector_degree_counts[key]
                sectors_used.append(sector)
            elif self.sector_only_counts.get(sector, 0) >= m:
                combined.update(self.sector_only_buckets[sector])
                types_used.add("sector_only")
                total += self.sector_only_counts[sector]
                sectors_used.append(sector)

        if combined:
            if types_used == {"sector_degree", "sector_only"}:
                bucket_type = "mixed"
            else:
                bucket_type = types_used.pop()
        elif degree and self.degree_only_counts.get(degree, 0) >= m:
            combined.update(self.degree_only_buckets[degree])
            bucket_type = "degree_only"
            total = self.degree_only_counts[degree]
        else:
            return empty

        return {
            "skills": [s for s, _ in combined.most_common(top_n)],
            "bucket_type": bucket_type, "bucket_size": total,
            "sectors_used": sectors_used,
        }


if __name__ == "__main__":
    t1 = []
    t1 += [{"sectors": ["ICT"], "highest_degree": "bachelor",
            "skills": ["python", "sql", "communication"]} for _ in range(25)]
    t1 += [{"sectors": ["ICT"], "highest_degree": "master",
            "skills": ["python", "machine_learning", "leadership"]} for _ in range(25)]
    t1 += [{"sectors": ["Retail"], "highest_degree": "bachelor",
            "skills": ["customer_service", "sales"]} for _ in range(2)]
    t1 += [{"sectors": ["Retail"], "highest_degree": "master",
            "skills": [{"uri": "http://example/skill/team_management", "label": "team management"}]}]
    t1 += [{"sectors": [], "highest_degree": "phd",
            "skills": ["research", "writing"]} for _ in range(5)]

    prior = SectorDegreePrior().fit(t1)

    r = prior.get_default_skills(["ICT"], "bachelor")
    print("1 ICT+bachelor:", r)
    assert r["bucket_type"] == "sector_degree" and r["bucket_size"] == 25

    r = prior.get_default_skills(["Retail"], "bachelor")
    print("2 Retail+bachelor (bucket of 2, no guard):", r)
    assert r["bucket_type"] == "sector_degree" and r["bucket_size"] == 2

    r = prior.get_default_skills(["Retail"], "phd")
    print("3 Retail+phd -> sector only:", r)
    assert r["bucket_type"] == "sector_only" and r["bucket_size"] == 3

    r = prior.get_default_skills([], "phd")
    print("4 no sector, phd -> degree only:", r)
    assert r["bucket_type"] == "degree_only" and "research" in r["skills"]

    r = prior.get_default_skills(["Unknown"], "bachelor")
    print("5 unknown sector, bachelor -> degree only:", r)
    assert r["bucket_type"] == "degree_only" and r["bucket_size"] == 27

    r = prior.get_default_skills(["Unknown"], "--")
    print("6 unknown sector, degree '--' -> nothing:", r)
    assert r["bucket_type"] is None and r["skills"] == []

    prior2 = SectorDegreePrior().fit(t1[:25] + t1[52:53])
    r = prior2.get_default_skills(["ICT", "Retail"], "bachelor")
    print("7 mixed:", r)
    assert r["bucket_type"] == "mixed"

    strict = SectorDegreePrior(min_bucket_size=20).fit(t1)
    assert strict.get_default_skills(["Retail"], "phd")["skills"] == []
    print("8 explicit guard still works")

    print("\nAll smoke-test assertions passed.")

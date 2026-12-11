"""
Month 2, Week 3: the integrated Tier 1-4 fallback chain (brief Section 4,
Table 3), combined into a single function that tags every profile with a
`data_completeness` label -- the exact field name the brief specifies.

Tier definitions (brief's Table 3). A profile's tier is decided by WHICH
FIELDS IT HAS, in order; the first condition that holds wins:
  Tier 1 "Full":     skills array populated -> use as-is.
  Tier 2 "Inferred": no skills, but occupation_uris holds an ESCO occupation
                     URI (in practice Revelio only) -> essential + optional
                     skills for that occupation from the ESCO table. As in
                     the brief, only occupation_uris is used; the free-text
                     `occupation` field is not matched.
  Tier 3 "Weak":     no skills, no resolvable occupation, but sector tags OR
                     a highest degree present -> empirical sector/degree
                     prior built only from real Tier 1 profiles
                     (tier3_sector_degree_prior.py). The profile is Tier 3
                     even when the prior has no data for it; it then gets
                     an empty skill set and tier_detail.prior_found=False.
  Tier 4 "Sparse":   none of the above -> excluded from skill-based
                     analyses; retained for geographic/demographic
                     analysis only (brief's Week 4 policy).

Labels: the brief's Month 2 table also mentions "full text / skills only /
occupation only / sparse". That is a description of which fields exist, not
the Section 4 tiers, so `data_completeness` uses the Section 4 labels and
each profile additionally carries `field_flags` (has_skills, has_occupation,
has_description, has_sector, has_degree), from which the other scheme can
be derived without re-running the chain.

`run_full_pipeline(...)` does the two-pass process the chain requires:
  Pass 1: fit the Tier 3 prior on genuine Tier 1 profiles only.
  Pass 2: assign a tier to every profile.
"""

from diagnostics.occupation_skill_lookup import (
    OccupationSkillLookup, tier2_lookup_skills_for_profile, extract_esco_occupation_uri)
from diagnostics.tier3_sector_degree_prior import (
    SectorDegreePrior, clean_degree, clean_sectors, MISSING)

DESCRIPTION_FIELDS = ("description", "content", "summary", "about")


def _present_text(value) -> bool:
    return isinstance(value, str) and value.strip().lower() not in MISSING


def _is_tier1(profile: dict) -> bool:
    return bool(profile.get("skills"))


def field_flags(profile: dict) -> dict:
    occ_uris = profile.get("occupation_uris")
    return {
        "has_skills": _is_tier1(profile),
        "has_occupation": bool(extract_esco_occupation_uri(occ_uris if isinstance(occ_uris, list) else [])),
        "has_description": any(_present_text(profile.get(f)) for f in DESCRIPTION_FIELDS),
        "has_sector": bool(clean_sectors(profile.get("sectors"))),
        "has_degree": clean_degree(profile.get("highest_degree")) is not None,
    }


def assign_data_completeness_tier(
    profile: dict,
    occ_lookup: OccupationSkillLookup,
    sector_prior: SectorDegreePrior,
) -> dict:
    """
    Returns a dict to be merged onto the profile record:
        {"data_completeness": "Full" | "Inferred" | "Weak" | "Sparse",
         "tier": 1 | 2 | 3 | 4, "skills_used": [...], "tier_detail": {...},
         "field_flags": {...}}
    """
    flags = field_flags(profile)

    def out(label, tier, skills, detail):
        return {"data_completeness": label, "tier": tier, "skills_used": skills,
                "tier_detail": detail, "field_flags": flags}

    if flags["has_skills"]:
        return out("Full", 1, profile["skills"], {"mechanism": "direct"})

    occ_uris = profile.get("occupation_uris")
    if not isinstance(occ_uris, list):  # e.g. "--"
        occ_uris = []
    tier2_result = tier2_lookup_skills_for_profile({**profile, "occupation_uris": occ_uris}, occ_lookup)
    if tier2_result["skills"]:
        return out("Inferred", 2, tier2_result["skills"], {
            "mechanism": "occupation_uris",
            "occupation_uri": tier2_result["occupation_uri"],
            "occupation_label": tier2_result["occupation_label"],
        })

    if flags["has_sector"] or flags["has_degree"]:
        r = sector_prior.get_default_skills(profile.get("sectors"), profile.get("highest_degree"))
        return out("Weak", 3, r["skills"], {
            "mechanism": "sector_degree_prior",
            "prior_found": bool(r["skills"]),
            "bucket_type": r["bucket_type"],
            "bucket_size": r["bucket_size"],
            "sectors_used": r["sectors_used"],
        })

    return out("Sparse", 4, [], {"mechanism": None})


def run_full_pipeline(profiles: list, esco_csv_path: str) -> list:
    occ_lookup = OccupationSkillLookup()
    occ_lookup.load(esco_csv_path)

    tier1_profiles = [p for p in profiles if _is_tier1(p)]
    sector_prior = SectorDegreePrior().fit(tier1_profiles)

    return [{**p, **assign_data_completeness_tier(p, occ_lookup, sector_prior)}
            for p in profiles]


def summarize_tier_distribution(tagged_profiles: list) -> dict:
    """Fraction of profiles at each tier -- the brief's explicit Week 3 requirement."""
    n = len(tagged_profiles)
    counts = {"Full": 0, "Inferred": 0, "Weak": 0, "Sparse": 0}
    for p in tagged_profiles:
        counts[p["data_completeness"]] += 1
    return {label: {"count": c, "fraction": round(c / n, 4) if n else 0.0}
            for label, c in counts.items()}


if __name__ == "__main__":
    import sys

    esco_csv_path = sys.argv[1] if len(sys.argv) > 1 else "data/esco_dataset/occupationSkillRelations_en.csv"

    synthetic_profiles = [
        {"source": "linkedin", "skills": ["python", "sql"], "occupation_uris": [], "sectors": ["ICT"], "highest_degree": "bachelor"},
        {"source": "linkedin", "skills": ["negotiation"], "occupation_uris": [], "sectors": ["Retail"], "highest_degree": "bachelor"},
        *[{"source": "linkedin", "skills": ["python", "communication"], "occupation_uris": [],
           "sectors": ["ICT"], "highest_degree": "bachelor"} for _ in range(20)],
        {"source": "revelio", "skills": [], "sectors": ["Culture"], "highest_degree": "master",
         "occupation_uris": ["http://data.europa.eu/esco/isco/C1323",
                             "http://data.europa.eu/esco/occupation/00030d09-2b3a-4efd-87cc-c4ea39d27c34"]},
        {"source": "jobs.de", "skills": [], "occupation_uris": [], "occupation": "Technical Director",
         "sectors": ["Culture"], "highest_degree": "master"},
        {"source": "stack-math", "skills": [], "occupation_uris": [], "sectors": ["ICT"], "highest_degree": "bachelor"},
        {"source": "degree-only", "skills": [], "occupation_uris": "--", "sectors": [], "highest_degree": "bachelor"},
        {"source": "no-prior", "skills": [], "occupation_uris": [], "sectors": ["Mining"], "highest_degree": "phd"},
        {"source": "unknown_source", "skills": [], "occupation_uris": [], "sectors": [], "highest_degree": "--"},
    ]

    tagged = run_full_pipeline(synthetic_profiles, esco_csv_path)
    by = {p["source"]: p for p in tagged}

    for p in tagged[:2] + tagged[-6:]:
        print(f"  {p['source']:<16} -> {p['data_completeness']:<9} tier={p['tier']} "
              f"mech={p['tier_detail'].get('mechanism')} n_skills={len(p['skills_used'])}")

    assert tagged[0]["tier"] == 1
    assert by["revelio"]["tier"] == 2 and by["revelio"]["tier_detail"]["mechanism"] == "occupation_uris"
    # free-text occupation is not used: falls through to Tier 3 on its sector/degree
    assert by["jobs.de"]["tier"] == 3
    assert by["stack-math"]["tier"] == 3 and by["stack-math"]["tier_detail"]["bucket_type"] == "sector_degree"
    assert by["degree-only"]["tier"] == 3 and by["degree-only"]["tier_detail"]["bucket_type"] == "degree_only"
    assert by["no-prior"]["tier"] == 3 and by["no-prior"]["tier_detail"]["prior_found"] is False
    assert by["unknown_source"]["tier"] == 4 and by["unknown_source"]["skills_used"] == []

    print("\nAll smoke-test assertions passed.")

#!/usr/bin/env bash
# Untrack obsolete and regenerable files. NOTHING is deleted from disk (git rm --cached); the files stay in your folder, only git stops tracking them.
# Dry run by default (prints what would go).  Real run:  bash cleanup_repo.sh --apply
# Run from the project root.
set -u
APPLY=0; [ "${1:-}" = "--apply" ] && APPLY=1
before=$(git ls-files | wc -l)
rm_list() {  # reads paths on stdin
  while IFS= read -r f; do
    [ -z "$f" ] && continue
    if [ $APPLY -eq 1 ]; then git rm -r --cached -q --ignore-unmatch -- "$f"; else echo "would untrack: $f"; fi
  done
}
tracked() { git ls-files | grep -E "$1" || true; }

# 1. archive/: backups and older versions of the Lesjeudis, Jobbland and Jobs.de runs (kept on disk and Drive)
tracked '^archive/' | rm_list
tracked '^archive_lesjeudis_clusters\.sh$' | rm_list

# 2. data/cluster/: every file is output of scripts 92/93/105-127; the final ones are added again after the reruns (git add -f)
tracked '^data/cluster/' | rm_list

# 3. docs/: script outputs of Month 4 (clusters, emergence, checks, figures). Authored documents and the Month 2/3 reports stay.
tracked '^docs/(clusters_|cluster_|composition_stability|df_|emergence_|esco_|final_clusters|firm_watchlist|grid_|ls_table|ls_skill|named_check|nuts2_|page_check|presence_line|reassign|sampling_check|seeded_|title_coherence|title_translation|titles_|topic_coherence|umap_named|location_audit|location_by_quarter|lightcast_block|sovereignty_wording|jump_example|baseline_place_titles|boards_concentration|channel_titles|collection_stability|title_inference|cluster_term|trade_rules_probe|posttag_rules_tags_v12)' | rm_list
tracked '^docs/fig/' | rm_list
tracked '^diagnostics/jump_example_' | rm_list

# 4. rendered / build files of the report (Quarto recreates them)
tracked '^deliverables/Month_4_methodology_akp\.(html|aux|log|tex|quarto_ipynb|quarto_ipynb_1)$' | rm_list
tracked '^deliverables/Month_4_methodology_akp_files/' | rm_list
tracked '^\.ipynb_checkpoints/' | rm_list
tracked '^tukey_fence_lesjeudis\.png$' | rm_list

# 5. duplicates and superseded inputs
tracked '^data/geo/(DE|FR|SE)\.zip$' | rm_list                 # the unzipped .txt files are kept
tracked '^data/raw/occupationSkillRelations_en\.csv$' | rm_list # same file as data/esco_dataset/occupationSkillRelations_en.csv
tracked '^lexicon/lexicon_v5_backup\.csv$' | rm_list

# 6. superseded scripts: placement of title-less postings (99d, replaced by clustering with the inferred titles) and the PNG figure script (128, the figures are now drawn in Quarto)
tracked '^diagnostics/(99d_reassign_inferred|128_oer_figures)\.py$' | rm_list

# 7. .gitignore so they do not come back
if [ $APPLY -eq 1 ]; then
  touch .gitignore
  for line in "archive/" "data/cluster/" "docs/fig/" "*.npy" "*.zip" ".ipynb_checkpoints/" "deliverables/*.html" "deliverables/*.aux" "deliverables/*.log" "deliverables/*.tex" "deliverables/*.quarto_ipynb*" "deliverables/*_files/"; do
    grep -qxF "$line" .gitignore || echo "$line" >> .gitignore
  done
  git add .gitignore
fi
after=$(git ls-files | wc -l)
if [ $APPLY -eq 1 ]; then echo "tracked files: $before -> $after"; else echo "dry run: $before tracked files now; nothing changed. Run with --apply."; fi

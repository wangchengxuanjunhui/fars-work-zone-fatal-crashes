# -*- coding: utf-8 -*-
"""Gate B v5 confirmation prompts (abstract wording clarified after v4 confirmation)."""
import hashlib, os
STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-工作区致命事故"
MS = os.path.join(STAGE3, "Manuscript_en_v5_TrafficInjuryPrevention.md")
APP = os.path.join(STAGE3, "Appendix_en_v5_TrafficInjuryPrevention.md")
COMMON = """You are a peer reviewer conducting the FINAL Gate B confirmation for Traffic Injury Prevention (Taylor & Francis; ISSN 1538-9588 / eISSN 1538-957X; SCIE, SSCI, MEDLINE; 26% acceptance rate; average 37 days to first post-review decision; subscription route no APC). Aims & Scope: traffic safety, crash causation, injury prevention and treatment, including Road infrastructure, Crash and injury epidemiology, Pedestrian safety, Evaluation of interventions. Instructions for Authors (T&F Online gcpi20, checked 2026-12-27): main text <=6,000 words; structured abstract <=450 words; <=6 keywords; figures and tables combined <=12; tables <=8 columns and <=10 rows (larger tables in Appendix); unnumbered headings; CSE author-year references, <=50.

BACKGROUND: Gate B round 1 (v1) raised 2 P0 and 8 P1 items, all fixed in v2. Round 2 (v3) re-review by independent vendors (DeepSeek deepseek-v4-pro, Qwen3.8-27B, Ling-flash-2.0, Seed-OSS-36B-Instruct) confirmed NO P0 remained and raised three reporting clarifications from Qwen3.8 (single-vehicle share trend label; chi-square df vs displayed categories; F(24,36) cluster-robust Wald basis) and one wording clarification from Seed-OSS (state FE coefficient interpretation). v4 implemented all four in Appendix notes plus one phrase in Results ("share trend", "joint cluster-robust Wald test"), and a v4 confirmation round by DeepSeek (verdict Accept, no P0/P1/P2), Ling-flash-2.0 and Seed-OSS confirmed all four items FIXED with NO P0 remaining. The only remaining v4 comment from Seed-OSS and Ling-flash-2.0 was that the abstract sentence "The 2000–2024 trend was not significant ... the 2010–2024 trend was positive ..., faster than all fatal crashes" did not explicitly anchor the trend to work-zone crashes. v5 changes ONLY that abstract sentence to: "The 2000–2024 trend in work-zone crashes was not significant (−0.758% per year, 95% CI −1.906 to 0.403), whereas the 2000–2019 trend was negative (−2.339% per year, 95% CI −3.756 to −0.901) and the 2010–2024 work-zone crash trend was positive (+3.753% per year, 95% CI 2.889 to 4.624), faster than the trend for all fatal crashes (+2.000% per year, slope difference 0.017 log units per year, t=3.63, p=0.001)." No other main-text sentence, number, table or reference changed. Word count remains 5,985 (main text), abstract is now 427 words (limit 450), 6 keywords, 12 display items, 22 references (9 Traffic Injury Prevention articles). Appendix v5 is identical to v4 except its header names the v5 manuscript. Gate evidence for v5: number reconciliation verify_numbers_en_v5.py 623/623 passed (0 failed, 2 recorded warnings); figure verification 474/474; writing_check pass; gate_text FAIL 0 / WARN 0; STROBE 34 sub-items with 33 Reported and 1 N/A; Gate A v5 proof visually inspected (main 16 pages, Appendix 6 pages, 25/25 text checks, 0 out-of-page blocks, 0 placeholders); paper_quality_gate 100/100; public repository URL in Data availability statement (public; anonymous read-back matched); no submission made.

INSTRUCTIONS:
1. Verify the v5 abstract sentence directly: does it now anchor the 2000–2024 and 2010–2024 trend and the comparison explicitly to work-zone crashes, with unchanged numbers? State FIXED or NOT FIXED.
2. State explicitly whether any P0 remains. If none, write "No P0 remains". List any remaining P0/P1/P2 (be concise; distinguish substantive issues from optional polish).
3. Brief four gate questions (1 sentence each): contribution supported; strength vs simplest benchmark; conclusions within evidence; journal scope/format fit.
4. Do NOT invent literature or numbers. If something cannot be verified from the text, say it is unverifiable.
5. Give Verdict = Accept / Minor revision / Major revision / Reject (before submission) and the top 3 remaining fixes (or state no further mandatory fix needed).

Keep the answer under 800 words. Required structure:
## Status of the v5 abstract clarification
## Problems (P0 / P1 / P2)
## Four gate questions (brief)
## Verdict
## Top 3 fixes"""
ROLE = {
 "deepseek": "ROLE: VERIFICATION reviewer. Audit the abstract wording and numbers against the rest of the manuscript and Appendix, confirm the v4 fixes remain intact in v5, and state whether any P0/P1 remains. ",
 "ling": "ROLE: INDEPENDENT third-vendor reviewer. Re-check the v5 abstract sentence you flagged in v4, confirm whether the surrounding text is now unambiguous, and state whether any substantive issue remains. Re-check directly in the v5 text any item you mention; do not rely on the prompt summary. ",
 "seed": "ROLE: ADVERSARIAL reviewer. Attack v5: test whether the abstract clarification fully resolves the ambiguity you raised, whether the low-unknown definition wording remains accurate without the historical-stability note (the text defines low-unknown states by 2020–2024 share <10% and does not claim historical stability; data show AL 17.02% 2010-2014, IA 25.93% 2010-2014, NM 18.52% 2015-2019), and whether any new inconsistency appears. ",
}
def build():
    ms = open(MS, encoding="utf-8").read(); app = open(APP, encoding="utf-8").read()
    for role, rh in ROLE.items():
        prompt = rh + "\n\n" + COMMON + "\n\n--- MANUSCRIPT v5 (English submission manuscript, Traffic Injury Prevention) ---\n" + ms + "\n\n--- APPENDIX v5 (Tables A1-A7) ---\n" + app
        out = os.path.join(STAGE3, "gateB_en_v5_prompt_%s.txt" % role)
        open(out, "w", encoding="utf-8", newline="\n").write(prompt)
        print(role, "chars", len(prompt), "sha256", hashlib.sha256(prompt.encode("utf-8")).hexdigest())
print("MS sha", hashlib.sha256(open(MS,'rb').read()).hexdigest())
print("APP sha", hashlib.sha256(open(APP,'rb').read()).hexdigest())
if __name__ == "__main__":
    build()

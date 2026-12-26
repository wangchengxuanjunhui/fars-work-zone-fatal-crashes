# -*- coding: utf-8 -*-
"""Build Gate B v4 confirmation prompts (post-v3-review clarifications) for manuscript v4."""
import hashlib, os
STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-工作区致命事故"
MS = os.path.join(STAGE3, "Manuscript_en_v4_TrafficInjuryPrevention.md")
APP = os.path.join(STAGE3, "Appendix_en_v4_TrafficInjuryPrevention.md")

COMMON = """You are a peer reviewer conducting a Gate B CONFIRMATION RE-REVIEW for Traffic Injury Prevention (Taylor & Francis; ISSN 1538-9588 / eISSN 1538-957X; SCIE, SSCI, MEDLINE, Scopus, TRID; 26% acceptance rate; average 37 days from submission to first post-review decision; subscription route has no APC). Aims & Scope: traffic safety, crash causation, injury prevention, and treatment, with general topics including Driver behavior; Road infrastructure; Crash and injury epidemiology; Pedestrian safety; Evaluation of interventions; Economic consequences; Emergency and clinical care. Instructions for Authors (T&F Online, gcpi20, checked 2026-12-27): main text <= 6,000 words; structured abstract <= 450 words; <= 6 keywords; figures and tables combined <= 12; tables <= 8 columns and <= 10 rows (larger tables in Appendix); unnumbered headings; CSE author-year references alphabetised, all authors, doi and PMID where available, <= 50 references.

THE TASK: This is the third Gate B round for the manuscript. Round 1 (v1) raised 2 P0 and 8 P1 items; v2 fixed them. Round 2 (v3) was independently re-reviewed by DeepSeek deepseek-v4-pro (verification), Qwen3.8-27B, inclusionAI Ling-flash-2.0 (new vendor) and ByteDance Seed-OSS-36B-Instruct (new vendor): all four found NO P0 remaining and confirmed P0-1 and P0-2 closed. Round 2 left three P1 reporting clarifications from Qwen3.8 (single-vehicle share trend label, chi-square df vs displayed categories, cluster-robust Wald df basis for F(24, 36)), one P1 wording clarification from Seed-OSS (state FE coefficient interpretation), and a request from Seed-OSS to state that low-unknown states had stable low shares historically (not adopted: the underlying data show several of the 13 states exceeded 10% in earlier periods, e.g. AL 17.02% in 2010-2014, IA 25.93% in 2010-2014, NM 18.52% in 2015-2019, so such a statement would be false). A second Seed-OSS P1 asked to make the abstract sentence "the 2010–2024 trend was positive ... faster than all fatal crashes" explicit that it applies to work-zone crashes; the sentence subject is the work-zone fatal crash series and the abstract wording was retained. Round 3 (v4) implements the following minimal changes, all in Appendix notes except one phrase in Results:
(a) Results single-vehicle sentence now reads "with a 2000–2024 share trend of −0.413% per year"; Appendix Table A5 note states that single-vehicle rows refer to crash counts and that the share trend is reported in Results.
(b) Methods now says the two-way fixed-effects specification "reported their joint cluster-robust Wald test"; Appendix Table A4 note states that R² refers to explained variance in the state-year type-unknown share outcome, that the linear-year coefficient is the average within-state annual change after adjusting for time-invariant state differences, and that the joint test is a cluster-robust Wald F test with 24 numerator df (24 year indicators) and 36 denominator df (37 state clusters minus one).
(c) Appendix Table A7 note states that the chi-square tests used the ungrouped FARS categories (10 functional-class codes and 9 lighting codes) before the small residual categories were combined in the table, and that the rural-urban test used the five displayed codes.
(d) Appendix Table A6 note states that the type-unknown share trend excluding 2010–2011 (+8.673% per year, 95% CI 7.546 to 9.813) is reported in Results as a supplementary outcome and is not one of the sixteen prespecified specifications.
(e) Word count updated to 5,985 (still <= 6,000); abstract 419 words (unchanged); 6 keywords; 12 display items; 22 references, 9 from Traffic Injury Prevention (each counted in the reference list: Hoque 2026, Islam 2022, Islam 2024, McMillan 2025, Rahman 2022, Thomas 2023, Viano 2025, Viano 2026, Yang 2015). Four references have no PMID because PubMed/NCBI E-utilities returned no record for them (Daniel 2000, Rathnasiri 2024, Shita 2025, Ullman 2018); DOIs are given.
(f) Data availability statement carries the public repository URL https://github.com/wangchengxuanjunhui/fars-work-zone-fatal-crashes (public; anonymous read-back matched).
Gate evidence for v4: number reconciliation 620/620 assertions passed (0 failed, 2 recorded warnings); figure verification 474/474; writing_check pass; gate_text FAIL 0 / WARN 0; STROBE 34 sub-items with 33 Reported and 1 N/A (100% of applicable); Gate A v4 proof visually inspected (main 16 pages, Appendix 6 pages, 25/25 text checks, 0 out-of-page blocks, 0 placeholders); paper_quality_gate 100/100; no submission made.

INSTRUCTIONS:
1. Confirm whether each v3 review item is resolved in v4: Qwen P1-1 (single-vehicle share trend label), Qwen P1-2 (chi-square df vs categories), Qwen P1-3 (F(24,36) cluster-robust basis), Seed P1-1 (state FE coefficient interpretation). State FIXED / NOT FIXED / NOT A DEFECT with one sentence each. For any reviewer claims you cannot verify from the text, say so.
2. Explicitly state whether any P0 remains. If none, write "No P0 remains". Then list any remaining P0/P1/P2 (if any), concise and concrete.
3. Answer the four gate questions briefly for v4 (1-2 sentences each): contribution supported; strength vs simplest benchmark; conclusions within evidence; journal scope/format fit.
4. Do NOT invent literature or numbers. If you cannot verify something from the text, say it is unverifiable.
5. Give Verdict = Accept / Minor revision / Major revision / Reject (before submission) and the top 3 remaining fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 1200 words. Required structure:
## Status of v3 review items
## Problems (P0 / P1 / P2)
## Four gate questions (brief)
## Verdict
## Top 3 fixes"""

ROLE = {
 "deepseek": "ROLE: VERIFICATION reviewer. Audit the four v4 clarifications and the numbers they touch: single-vehicle share trend −0.413%/yr (95% CI −0.634 to −0.191) versus Table A5 crash-count trend −1.168%; chi-square df 9 and 8 versus 10 functional-class codes and 9 lighting codes; F(24, 36) cluster-robust Wald with 37 state clusters; Table A6 sixteen prespecified specifications plus the supplementary type-unknown share outcome. Verify the Appendix notes match the data statements and that no placeholder remains. ",
 "ling": "ROLE: INDEPENDENT THIRD-VENDOR reviewer (new vendor relative to the original v1 panel). Give a fresh, balanced assessment of v4: are the v1/v3 issues resolved, is the paper publishable in Traffic Injury Prevention, are there any remaining substantive weaknesses, and what would you still demand? If you previously commented on the rural-urban sum or reference count in v3, re-check the v4 text directly: Table A7 lists urban 4,681, rural 2,887, trafficway not in state inventory 8, not reported 1, unknown 1 (sum 7,578) and the reference list contains 9 Traffic Injury Prevention articles out of 22 (Hoque 2026, Islam 2022, Islam 2024, McMillan 2025, Rahman 2022, Thomas 2023, Viano 2025, Viano 2026, Yang 2015); state whether your earlier concern was a misreading. ",
 "seed": "ROLE: ADVERSARIAL reviewer (new vendor relative to the original v1 panel). Attack v4: test whether the four clarifications are accurate and sufficient, whether the retained abstract wording ('the 2010–2024 trend was positive ... faster than all fatal crashes') is acceptable or still ambiguous, whether the non-adoption of the low-unknown stability note is justified by the data (AL 17.02% 2010-2014, IA 25.93% 2010-2014, NM 18.52% 2015-2019 exceed 10%), and whether any new inconsistency was introduced. ",
 "qwen": "ROLE: INDEPENDENT reviewer (continuity vendor; you raised three P1 items in v3). Re-check v4 directly and confirm whether your three P1 items (single-vehicle share trend label; chi-square df versus displayed categories; F(24,36) cluster-robust basis) are now fully fixed, and whether any P0/P1/P2 remains. ",
}

def build():
    ms = open(MS, encoding="utf-8").read(); app = open(APP, encoding="utf-8").read()
    for role, rh in ROLE.items():
        prompt = rh + "\n\n" + COMMON + "\n\n--- MANUSCRIPT v4 (English submission manuscript, Traffic Injury Prevention) ---\n" + ms + "\n\n--- APPENDIX v4 (Tables A1-A7) ---\n" + app
        out = os.path.join(STAGE3, "gateB_en_v4_prompt_%s.txt" % role)
        open(out, "w", encoding="utf-8", newline="\n").write(prompt)
        print(role, "chars", len(prompt), "sha256", hashlib.sha256(prompt.encode("utf-8")).hexdigest())
print("MS sha", hashlib.sha256(open(MS,'rb').read()).hexdigest())
print("APP sha", hashlib.sha256(open(APP,'rb').read()).hexdigest())
if __name__ == "__main__":
    build()

---
{"title":"Practice files","description":"Run four exercises with synthetic data. Keep each exercise in its own project so that the output is easy to interpret.","weight":8,"chapter":true}
---

Download {{< file "practice.zip" >}} and extract it, or download individual files below. Expected results refer to 0.69.0 modules. Keep the input files unchanged. The R example is for static inspection.

## 1 · Three formula findings

Add {{< file "original.xlsx" >}} as **Source data**, name it Main figure 1 and run Standard Scan. Inspect the Assay sheet before checking these answers.

{{< mark "D4" >}}
### D4 · Broken reference

The formula `=#REF!+1` cannot resolve its reference. D3 and D5 use C from their own row. Check an earlier version before restoring `=C4+1` in the exercise copy.

{{< mark "B5" >}}
### B5 · Constant among formulas

The cell contains 45. The neighboring rule would give 9 × 2 = 18. Check whether an exception is authorized. For this exercise, the corrected workbook uses `=$A5*A$2`.

{{< mark "C7" >}}
### C7 · Changed range

`=SUM(A7:B6)` spans two rows. The intended range in this exercise is A7:B7. Verify the affected total and its dependent check cell.

Create another project with {{< file "corrected.xlsx" >}} alone. The formula check yielded zero findings there. Compare all three locations manually. For version testing, keep the same input filename using separate folders and copies.

## 2 · Similar image regions

Add {{< file "panels.png" >}} as **Original figures** and give it a label. Inspect the single within-image match. Locate the upper-left patch near (20, 16) and lower-right patch near (488, 152) in pixels. Compare orientation and landmarks. Record what additional acquisition information you would need in a real project.

## 3 · Declared simulation

Add {{< file "simulation.csv" >}} as **Source data**. Standard screening produced one simulation-pattern record at Data A2:A51. Read the header. These values were intentionally simulated. Record the disclosure rather than treating the pattern as proof of misconduct. Repeat with Deep Scan in another project to inspect coverage and overlaps.

## 4 · Paired visits and a reported P value

Import {{< file "excerpt.docx" >}} as **Manuscript**, {{< file "visits.csv" >}} as **Source data** and {{< file "review.R" >}} as **Analysis code**. Keep these filenames together. Do not run the script.

1. Read the last paragraph. For a two-sided test, t(5) = 3.46 implies P ≈ 0.01804, inconsistent with 0.82. Confirm the two-sided assumption in Methods.
2. Inspect the code check. The pre and post groups each have six records, but E01 and E02 swap positions. The script pairs by row. Verify subject IDs before using the scores.
3. Align by subject ID on a copy. Post minus pre gives 3, 2, 1, 4, 0, 2. An independent paired calculation gives t ≈ 3.4641 and P ≈ 0.01796. Rounding the reported t explains the small difference from step 1. The exercise has two separate issues.

For a real workbook with no numeric flags, try [case G03]({{< relref "cases" >}}#G03).

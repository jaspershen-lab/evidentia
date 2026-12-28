---
{"title":"Link the evidence","description":"Work from one reported result back to a specific population, method and set of cells.","weight":4,"chapter":true}
---

## Manuscript statistics

Open the document statistics result. Read the quoted passage next to the PDF page or DOCX paragraph. Check the statistic, degrees of freedom, inequality, tail and adjustment. A reported t statistic and degrees of freedom can give an expected P value even without a table. This checks the reported pair. Reproducing the underlying analysis requires the data and study design.

Choose the project table in the mapping editor. Select the sheet and ranges, excluding headings and summaries. Confirm the experimental unit and method. For paired data, compare both ID ranges, missing visits and exclusions before saving. Check the test direction and whether P values have been adjusted. A literal discrepancy may disappear after accounting for rounding. If multiple tests occur in one sentence, verify the panel attached to each.

## Panels and source tables

1. Select a figure link candidate. Read the panel letter and surrounding legend. Distinguish main, extended and supplementary figures with the same number.
2. Inspect the sheet preview. Check variable, time, treatment, units and population. Verify the actual range. A plot of means may require summaries of individual observations.
3. For extracted points, verify axis scales and calibration, especially logarithms. Look for overlapping symbols, error bars and hollow markers before accepting the count.
4. Record reviewer, basis, experimental unit, population and exclusions. Use **Confirm link** or **Confirm & compare** only when the evidence supports the match. Reject a wrong link or keep it unresolved when alternatives remain.

## Sample and matrix mapping

With eligible source tables, expand **Sample mapping & matrix analysis** in the plan. Identify the matrix and sample information, verify orientation, sample IDs, group names and exclusions. Review duplicate and unmatched IDs. Record technical replicates separately from biological units.

Verify the two groups, contrast direction, input scale and pairing before opting into calculation. The supplied scale and the set of tested features affect fold changes and FDR. Check whether all tested features are present before interpreting corrected values or differential counts. Select **Save mapping** or discard pending changes before proceeding. Retain the original workflow for adjusted models or unsupported designs.

## Code and data

Add R or Python files under **Analysis code**, alongside their input tables. Inspect file references, column names, filtering, recoding, group levels and pairing order. Trace any temporary output to the script that produced it. A renamed attachment needs independent confirmation from its headers, sample IDs and documented origin. Static checks do not execute scripts. An unresolved dynamic path requires a manual record of the actual run.

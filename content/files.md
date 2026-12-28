---
{"title":"Files & projects","description":"Choose the narrowest set of files that can answer your question. Add source material when a result needs to be reproduced.","weight":2,"chapter":true}
---

## Choose the right slot

| Upload area | Format | Number | Used for |
|---|---|---|---|
| Manuscript | PDF, DOCX | 0–1 | Results, statistics, legends |
| Supplementary materials | PDF, DOCX | 0–1 | Supplement results and comparison |
| Source data | XLSX, CSV, TSV | Multiple | Cells, formulas, patterns, matrix checks |
| Original figures | PNG, JPEG, TIFF | Multiple | Panel and region similarities |
| Analysis code | R, PY | Multiple | Static input, group and method checks |

Every category is optional. Add at least one file. The combined limit is **32 files**. Each PDF may be up to **32 MiB**, each script **1 MiB**, each other file **16 MiB**. Use UTF-8 for delimited tables and scripts. Extract archives before import. PDF pages also enter image checks. Include original image files for details lost in compression.

## Name and verify each input

Choose a label beside every table and original image. A workbook and a panel may share **Main figure 1**. Use **Custom name** for a specific panel such as Main figure 1B. Save the custom label before moving on. Labels leave the original files unchanged. They help you find evidence but cannot establish which cells produced the panel.

Use distinct filenames across the project. For duplicate exports called data.csv, make clearly named copies and record the correspondence to paths in the code. Never silently replace an earlier export. If you need several supplement documents, run separate projects with the same manuscript and keep a list of cross-project comparisons to do manually.

## Preserve the data structure

Keep native XLSX for formula checks. A CSV loses formulas, other tabs and formatting. Protect leading zeros in IDs, decimal separators, missing values and units. Compare imported row counts with the export. Do not sort paired columns independently.

## Store and resume

The parent folder receives a project containing material copies, results and decisions. Back up the entire closed folder to an approved location. Keep `evidentia.json` with its related files. Use **Open project** to resume a draft or inspect a saved run. Do not edit project internals or run concurrent writes to one project.

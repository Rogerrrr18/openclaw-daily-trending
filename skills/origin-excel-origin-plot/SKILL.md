---
name: origin-excel-origin-plot
description: Build Origin graph projects (.opju) directly from Excel thermal-analysis style tables (Temp/TG and Temp.1/DTG). Use when the user asks to draw Origin plots from Excel data, batch-generate Origin projects, or recreate TG+DTG dual-axis graphs from xlsx files.
---

# Origin Excel Origin Plot

Use this skill to convert Excel files into ready-to-open Origin projects with TG+DTG dual-axis plotting.

## Quick Workflow

1. Confirm input folder contains `.xlsx` files with columns:
   - `Temp`, `TG`, `Temp.1`, `DTG`
2. Run the bundled script:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/build_origin_opju_from_excel.ps1 -Folder "<folder>"
```

3. Check outputs in the same folder:
   - `<basename>_from_excel.opju`

## Batch Input Customization

Override file list when needed:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/build_origin_opju_from_excel.ps1 \
  -Folder "<folder>" \
  -Files @('A.xlsx','B.xlsx')
```

Override output suffix:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/build_origin_opju_from_excel.ps1 \
  -Folder "<folder>" \
  -OutputSuffix '_origin_project.opju'
```

## Notes

- Save format is `.opju` (Origin 2024 default).
- If `.opj` is required, save from a compatible older Origin environment.
- If an Excel file is locked/open in another program, close it first and rerun.

# Week 1 Fix Log — U.S. Institution Data
Intern: Muskaan Fatima
Date: 2026-12-03

---

## Issue 1
- Script: Terminal setup
- Problem: Ran Mac commands (unzip, duplicate mkdir) in Windows PowerShell
- Error: Red error messages in PowerShell
- Fix: Ignored Mac-specific errors; confirmed Windows Expand-Archive 
  had already extracted zip successfully. Verified with dir raw_data 
  (all 10 files present).
- Status: RESOLVED

## Issue 2
- Script: 05_qa_validation.py
- Problem: SyntaxError — unterminated f-string literal at line 49
- Error: SyntaxError: unterminated f-string literal (detected at line 49)
- Fix: Removed all f-strings from script; replaced with string 
  concatenation using + operator to avoid Notepad encoding issues.
- Status: RESOLVED

## Issue 3
- Script: 05_qa_validation.py (second attempt)
- Problem: SyntaxError — '[' was never closed at line 41
- Error: SyntaxError: '[' was never closed
- Fix: Rewrote script completely without f-strings or bracket-heavy 
  print statements. Final version ran successfully.
- Status: RESOLVED

---

## QA Result
All 5 scripts ran successfully.
Week 1 validation PASSED — all counts match fixture across 12 US cities.
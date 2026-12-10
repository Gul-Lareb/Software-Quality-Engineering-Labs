# Software Quality Engineering: Recorded Outputs

This package contains visual reports for **39 manifest entries**. It reports the supplied status and execution mode for each entry; actual execution, manual work, and simulation are labeled explicitly.

## Open the results

- `All_Lab_Outputs.pdf`: combined report with terminal outputs and supplied image evidence.
- `Lab_Overviews/`: compact lab-by-lab navigation images. These contain previews, not complete logs.
- `Task_Cards/`: legible PNG terminal cards and uncropped, scaled image previews. Long stdout continues on additional cards.
- `Evidence/`: byte-for-byte copies of the supplied raw logs, original screenshots, and optional generated-result summaries.
- `execution_manifest.json`: the source execution records.
- `rendered_index.json`: mapping from each entry to its cards, logs, and screenshots.

## Reading the evidence

Status and exit codes are reproduced from the manifest. An expected or deliberate failure is still shown as such. A missing or empty log is described as unavailable or empty; no output is invented to fill it.

When supplied, a result-file summary derived from saved CSV/JSON reports appears in its own section labeled **Generated result file contents (not terminal output)**. Overview excerpts prefer this result summary when it is available and identify it as a result file rather than console output. The real stdout and stderr remain separate and unchanged in their raw evidence files.

Terminal visuals preserve stdout lines and wrap long lines. Absolute path prefixes through `Software-Quality-Engineering-Labs/` are shortened to `<project>/` only in the display. If stderr exceeds 40 lines, PNG terminal cards show its beginning and end with an explicit omission note. The PDF contains complete stdout and stderr; byte-identical raw logs remain in Evidence. For display, ANSI style escapes are removed, tabs are expanded, and carriage returns are shown as line breaks; original log bytes remain unchanged.

Screenshot previews are scaled to fit without cropping. Full-resolution originals are retained. A manual item or simulated run should not be presented as a successful live website execution.

Report generated: 2026-12-09T17:24:00+05:00

## Task index

| Lab | Task | Category | Status | Execution mode |
| --- | --- | --- | --- | --- |
| Lab-01 | Task-01 | Tasks | Completed | Actual Selenium execution on local navigation practice pages |
| Lab-01 | Task-02 | Tasks | Completed | Actual Selenium execution on local navigation practice pages |
| Lab-01 | Task-03 | Tasks | Completed | Actual Selenium execution on local navigation practice pages |
| Lab-01 | Task-04 | Tasks | Completed | Actual Selenium execution on local navigation practice pages |
| Lab-01 | Task-05 | Tasks | Completed | Actual Selenium execution on local navigation practice pages |
| Lab-01 | Task-06 | Tasks | Completed | Actual Selenium execution on local navigation practice pages |
| Lab-02 | Task-01 | Tasks | Completed | Actual Selenium execution on local SauceDemo snapshot; demonstration roll number DEMO |
| Lab-02 | Task-02 | Tasks | Completed | Automated equivalent of manual exploration on local SauceDemo snapshot; original interactive Task 2 not executed |
| Lab-02 | Task-03 | Tasks | Completed | Actual reporting-script execution using recorded local-snapshot observations and assistant-proposed classifications |
| Lab-02 | Task-04 | Tasks | Completed | Actual report-generation execution from observed local-snapshot evidence; severity and priority are assistant-proposed |
| Lab-02 | Exercise-01 | Exercises | Completed | Actual worksheet execution; assistant-proposed triage and explicitly simulated developer fix/retest; no peer review performed |
| Lab-02 | Exercise-02 | Exercises | Completed; 3 conditions need specification | Actual worksheet execution from six automated local-snapshot observations; no invented challenge defects |
| Lab-03 | Task-01 | Tasks | Completed | Actual Selenium execution on local demonstration targets |
| Lab-03 | Task-02 | Tasks | Completed | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-03 | Task-03 | Tasks | Completed | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-03 | Task-04 | Tasks | Completed | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-03 | Task-05 | Tasks | Completed | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-03 | Task-06 | Tasks | Completed | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-04 | Task-01 | Tasks | Completed | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-04 | Task-02 | Tasks | Completed | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-04 | Task-03 | Tasks | Completed | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-04 | Exercise-01 | Exercises | Completed | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-04 | Exercise-02 | Exercises | Completed | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-04 | Exercise-03 | Exercises | Completed | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-05 | Task-01 | Tasks | Completed - local source snapshot | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-05 | Task-02 | Tasks | Completed - local source snapshot | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-05 | Exercise-01 | Exercises | Completed - local source snapshot | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-05 | Exercise-02 | Exercises | Completed - local source snapshot | Actual Selenium execution on unchanged local DemoQA source snapshot |
| Lab-06 | Task-01 | Tasks | Completed - local demonstration | Actual Selenium execution on generated local demonstration pages |
| Lab-06 | Task-02 | Tasks | Completed - local demonstration | Actual Selenium execution on generated local demonstration pages |
| Lab-06 | Task-03 | Tasks | Expected failure demonstration | Actual Selenium execution on the script's native local data-page demo; no URL substitution |
| Lab-06 | Exercise-01 | Exercises | Completed - local demonstration | Actual Selenium execution on generated local demonstration pages |
| Lab-06 | Exercise-02 | Exercises | Completed - local demonstration | Actual Selenium execution on generated local demonstration pages |
| Lab-06 | Exercise-03 | Exercises | Failed - local-target title mismatch | Actual Selenium execution on generated local demonstration pages |
| Lab-07 | Task-01 | Tasks | Completed | Actual Selenium execution on local DemoQA snapshot |
| Lab-07 | Task-02 | Tasks | Observed validation failure: letters retained | Actual Selenium execution on local DemoQA snapshot |
| Lab-07 | Task-03 | Tasks | Completed | Actual Selenium execution on the script's own local data page; no URL substitution |
| Lab-07 | Exercise-01 | Exercises | Completed | Actual Selenium execution on local DemoQA snapshot |
| Lab-07 | Exercise-02 | Exercises | Completed | Actual Selenium execution on local DemoQA snapshot |

# Bad Input Retest — Varun

> Historical test record. See the [20 December review](release_20Dec2026.md) for the later K02 comparison, recovery checks, phone sign-off and release tags. Original results below retain their test dates.

**Test date:** 19 December 2026
**Application:** Live Streamlit application

| Test Image | Test Description | Result |
|---|---|---|
| no_dots.png | Blank white image | Friendly message displayed indicating no picture/dots were found. No crash. |
| blurry.png | Heavily blurred kolam image | Handled successfully without crashing. |
| very_dark.png | Very dark kolam image | Handled successfully without crashing. |

## Summary

- Bad-input images created: 3
- Bad-input images tested: 3
- Application crashes: 0

**Result:** All three bad-input images were tested successfully. The application handled them without crashing.

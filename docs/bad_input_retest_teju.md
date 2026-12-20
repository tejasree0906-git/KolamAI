# Kolam AI — Bad Input and Recovery Testing

> Historical test record. See the [20 December review](release_20Dec2026.md) for the later K02 comparison, recovery checks, phone sign-off and release tags. Original results below retain their test dates.

## 1. Test Information

- Tester: Tejasree
- Date: 19 December 2026
- Branch: teju-ui
- Application commit: e95b161
- Environment: Local Streamlit application
- Testing method: Manual functional testing
- Recovery image: K01

## 2. Objective

To verify that the application handles invalid, unusual and
low-quality images safely without crashing and continues to
process valid images successfully in the same session.

## 3. Testing Procedure

1. Upload each test image individually.
2. Attempt to process the image where possible.
3. Observe the application response.
4. Record any error messages or successful processing.
5. Upload K01 in the same session.
6. Verify that the K01 animation works correctly.

## 4. Test Results

| Test ID | Input | Actual behaviour | Crash | K01 recovery | Result |
|---|---|---|---|---|---|
| B01 | fake.png | Invalid image rejected with a friendly message | No | Successful | PASS |
| B02 | tiny.png | No dots detected. Friendly error displayed | No | Successful | PASS |
| B03 | huge.jpg | Loose line end detected. Tracing safely rejected | No | Successful | PASS |
| B04 | no_dots.png | No dots detected. Friendly error displayed | No | Successful | PASS |
| B05 | blurry.png | All dots appeared recognised by visual inspection. Animation completed successfully | No | Successful | PASS |
| B06 | very_dark.png | All dots appeared recognised by visual inspection. Animation completed successfully | No | Successful | PASS |

## 5. Observed Error Messages

### B01 — fake.png

> This file is not a picture I can open.

### B02 — tiny.png

> I could not find any dots in the picture.

### B03 — huge.jpg

> This picture is too blurry, or it has a stray mark.
> I found a loose line end, so I cannot trace it safely.
> Please try a sharper picture.

### B04 — no_dots.png

> I could not find any dots in the picture.

## 6. Summary

| Metric | Result |
|---|---|
| Total test cases | 6 |
| Safety tests passed | 6 |
| Application crashes | 0 |
| Gracefully rejected inputs | 4 |
| Successfully processed inputs | 2 |
| Successful recovery tests | 6/6 |

## 7. Observations and Limitations

- Invalid image contents were handled safely.
- Images without detectable dots produced meaningful feedback.
- The large image reached path validation and was rejected
  because of a loose line end.
- The tested blurry and dark images were processed successfully.
- Dot recognition was checked visually for these two images.
- Numerical accuracy and complete path correctness were not
  independently measured during these tests.
- These results do not establish robustness across all blurry,
  dark or real-world photographs.

## 8. Conclusion

All six tested inputs were handled without application crashes.
The application remained usable after every test and successfully
generated the K01 animation in all six recovery checks.

Overall bad-input safety testing status — PASS.

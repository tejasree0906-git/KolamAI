# Kolam AI | Local pre-commit regression

> Historical test record. See the [20 December review](../../release_20Dec2026.md) for the later K02 comparison, recovery checks, phone sign-off and release tags. Original results below retain their test dates.

19 Dec 2026, 16:28 +0530 · teju-ui · pre-commit test, verified against commit a010039

**50 of 50 passed.** The same 25 reference designs were tested through two routes. These results measure regressions on the tuning set.

## Coverage

- Streamlit AppTest uploaded the actual PNG bytes, then used Browse gallery and each matching sample button. A single session switched designs to check stale results and clear the previous upload.
- Each selection matched the SHA-256 of the file. The resized original matched the input, all five stages decoded, and their image bytes matched between routes.
- Counts matched data/labels.csv. Dot locations, crossings, dimensions and every strand coordinate matched the saved results/path_kNN.json records.
- Each Animation frame received the validated coordinates. Node executed the embedded player code with simulated canvas and timing APIs. Play, pause, restart, guide, speed, step forward/back and seek were checked. At completion every drawn path and dot matched the reference.
- No browser visual review, live deployment, camera or download test is included in this run. Timings measure Explore to Stages in AppTest, excluding browser and network overhead.

## Results by design

| Design | Dots | Strands | Upload | Gallery | Upload seconds | Gallery seconds |
|---|---:|---:|---|---|---:|---:|
| k01.png | 9 | 1 | PASS | PASS | 0.744 | 0.606 |
| k02.png | 9 | 3 | PASS | PASS | 1.17 | 0.426 |
| k03.png | 9 | 3 | PASS | PASS | 0.817 | 0.44 |
| k04.png | 9 | 1 | PASS | PASS | 0.896 | 0.387 |
| k05.png | 9 | 2 | PASS | PASS | 0.781 | 0.329 |
| k06.png | 9 | 3 | PASS | PASS | 1.464 | 0.317 |
| k07.png | 9 | 1 | PASS | PASS | 0.61 | 0.357 |
| k08.png | 9 | 3 | PASS | PASS | 1.027 | 0.451 |
| k09.png | 9 | 1 | PASS | PASS | 0.892 | 0.575 |
| k10.png | 9 | 2 | PASS | PASS | 1.007 | 0.494 |
| k11.png | 9 | 1 | PASS | PASS | 0.749 | 0.402 |
| k12.png | 9 | 3 | PASS | PASS | 0.727 | 0.46 |
| k13.png | 9 | 1 | PASS | PASS | 1.049 | 0.38 |
| k14.png | 9 | 3 | PASS | PASS | 0.713 | 0.808 |
| k15.png | 9 | 3 | PASS | PASS | 1.39 | 0.33 |
| k16.png | 12 | 2 | PASS | PASS | 0.478 | 0.481 |
| k17.png | 12 | 4 | PASS | PASS | 1.144 | 0.368 |
| k18.png | 12 | 2 | PASS | PASS | 0.507 | 0.339 |
| k19.png | 12 | 4 | PASS | PASS | 0.42 | 0.332 |
| k20.png | 12 | 4 | PASS | PASS | 0.498 | 0.472 |
| k21.png | 13 | 3 | PASS | PASS | 0.803 | 0.319 |
| k22.png | 13 | 3 | PASS | PASS | 0.533 | 0.489 |
| k23.png | 13 | 1 | PASS | PASS | 0.324 | 0.698 |
| k24.png | 13 | 2 | PASS | PASS | 0.346 | 0.451 |
| k25.png | 13 | 1 | PASS | PASS | 0.862 | 1.77 |

Upload median 0.781 s, maximum 1.464 s.

Gallery median 0.440 s, maximum 1.770 s.

## Evidence audit | 19 Dec 2026, 17:33 IST

The test ran at 16:28 IST. The source snapshot still matches the committed app, pipeline and reference files. The earlier playback CSV sampled the number of visible lines after Reset. That produced zero in its strands column. The coordinate assertions ran before Reset. We reran the simulated controls on the 50 saved player payloads and captured the count before Reset. All 50 now match the corresponding Streamlit strand counts. No product code changed in this audit.

For review, compare results.csv with playback.csv by route and design ID. The reproducible checks in the evidence archive use the project virtual environment from the project root and Node.js for the player simulation. Run regression50.py from the project root, then run node check50.js from the folder containing the scripts. Use a fresh folder for each suite so evidence is not overwritten.

### Open check | K02 strand count

The morning live record in docs/retest_teju.md says one strand for K02. Both local routes and the saved path show three. All three records agree on nine dots. Preserve the observations. Recheck the same k02.png on the final live build, capture a screenshot and revision, then compare paths before claiming live parity. The cause is unknown.

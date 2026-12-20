# Kolam AI | Review build record, 20 December 2026

**Feature freeze approved on 20 December 2026.** Teju confirmed that Varun’s second phone passed without blocking issues and that both teammates approved the build. The team published [day1-done](https://github.com/tejasree0906-git/KolamAI/tree/day1-done) and [v2-review](https://github.com/tejasree0906-git/KolamAI/tree/v2-review). Both resolved to [446e017](https://github.com/tejasree0906-git/KolamAI/commit/446e017d89c859a4d2b0c9983270a61fe8b46ebc), matching main at publication. The earlier recovery tag safety-before-day2 remains at 48b4849. The freeze is a team agreement. Branch protection was unchanged.

[First phone](final_retest_teju.md) · [Second phone](final_retest_varun.md) · [Failure log](failures.md) · [Earlier evidence](proof/19Dec2026/README.md) · [Live studio](https://kolam-ai.streamlit.app)

## How the project reached review

| Stage | What changed and why |
|---|---|
| November baseline | The pipeline completed 18 of 25 drawings. Lowering the minimum dot area recovered small dots. Reducing the maximum area to 300 instead dropped completion to 19 after an earlier 23. The team restored the larger maximum and tested each change across the set. |
| Graph cleanup | Pruning short tails and isolated specks reduced false endpoints. A duplicate-dot rule restored the correct count on K10. Merging split crossings within five pixels corrected its visible route even though closure checks had already passed. |
| 19 Dec baseline | The recovery point was 48b4849. Teju checked K01–K13 live and Varun checked K14–K25. All 25 were recorded as passes. Varun did not log individual counts. The original K02 note recorded one strand. |
| Photo trial | Nine of ten photos stopped at the graph and one had no detected dots. Settings tried using U05 generated two GIFs on the same ten images. U05 lost a loop and U10 found 17 of 24 dots. Neither reconstruction was fully correct. |
| Studio | 5878d5a added the canvas player and GIF export. a010039 integrated Upload, Stages, Animation and Gallery. The same 25 designs passed through two routes, giving 50 cases. Player simulation exercised drawing commands and controls. A reporting bug sampled the strand counter after reset. Sampling at completion restored agreement in all 50 records. |
| Performance and recovery | Skipping the unused server GIF cut a local K24 measurement from 5.512 to 0.344 seconds. A stale pipeline signature then caused valid images to receive a misleading warning. Restarting, checking the signature and distinguishing internal errors restored valid processing. These timings apply to that local experiment. |
| Camera and validation | e95b161 introduced optional capture with file fallback. e5a94bd documented six manual cases. Separately, Varun reported no crashes on blank, blurred and dark inputs on 19 Dec. |
| Integration | Two conflicts in the uploader and preview were resolved in a610c8b. The merge retained camera capture, fallback and preview guidance alongside Varun’s 5223081 graph metrics, privacy text and tests. 84b3d73 recorded the first phone. 446e017 updated the failure log. These last two commits changed documentation only. |
| 20 Dec release | The team reviewed the repeat checks. Teju confirmed Varun’s phone passed without blockers and both approved the freeze. Both annotated tags were published together and checked against remote main. No application patch was needed. |

## What the checks establish

- **Local tests** — Five pytest cases passed. The integrated main_integration_01 run completed 25/25 with expected dots and reported all strands closed. The separate 20 December AppTest repeat matched the expected dots and earlier strand counts for every design. Strand counts are comparisons with prior output, not independently labelled truth.
- **Teju’s phone** — K01 camera capture and recognition worked. Switching the camera off restored file upload. Gallery, five stages, play, pause, resume, replay, speed, seek, stepping in both directions and downloaded GIF playback worked. K03, K11, K17, K22 and K25 completed with 9, 9, 12, 13 and 13 dots respectively.
- **Varun’s phone** — Teju confirmed an overall pass with no blockers. Device model, browser, exact time, individual counts, screenshots and control-by-control results were not supplied separately. The earlier K14–K25 report belongs to a different session.
- **Limits** — The 25 known designs informed tuning. Only 11 have a documented finger-trace check in the original results. Closure alone can miss a missing loop. A successful K01 capture does not establish general camera accuracy. Independent graph verification, path length, elapsed-time reporting and an explicit About version remain outside the signed-off claims.

### K02 investigation

The 19 December live upload note recorded nine dots and one strand. Both earlier local routes and the saved path reported three strands. On 20 December the live desktop test selected **Gallery → Use K02 → Explore → Path**. The app showed **9 dots, 16 nodes, 32 edges, 16 junctions, 0 endpoints and 3 strands**. The local simulated upload also returned 9 and 3.

The current observations agree. The earlier discrepancy did not recur. Its cause remains unknown. The live page did not expose a Git SHA. The Path screenshot is in the chat. The local stage files are separate evidence. If this recurs, retain the exact input, route, timestamp, displayed counts and trace before changing the algorithm.

### Recovery on the frozen source

Streamlit AppTest supplied file bytes through a simulated uploader. Each case was followed by K01 in the same session. The app returned nine dots and one strand for K01 six times. No matching studio temporary files remained in uploads or results at the final inspection.

| Input | Observed response | K01 afterward |
|---|---|---|
| blurry.png | Accepted, 9 dots and 3 strands | 9 dots, 1 strand |
| fake.png | Could not decode the renamed text file | 9 dots, 1 strand |
| huge.jpg | Stopped at a loose line end | 9 dots, 1 strand |
| no_dots.png | No dots found | 9 dots, 1 strand |
| tiny.png | No dots found | 9 dots, 1 strand |
| very_dark.png | Accepted, 9 dots and 3 strands | 9 dots, 1 strand |

Four inputs stopped safely. Two completed. Acceptance does not establish visual accuracy. The large image stopped because of its graph, not a file-size rule. This automated repeat covers processing and recovery. The earlier manual run on e95b161 also checked playback. The automated test named test_fake_png_rejected uses a valid dot-grid PNG, so the renamed text case adds distinct decoder coverage.

## Per-design local comparison

| Design | Expected dots | Observed dots | Prior strands | Observed strands |
|---|---:|---:|---:|---:|
| K01 | 9 | 9 | 1 | 1 |
| K02 | 9 | 9 | 3 | 3 |
| K03 | 9 | 9 | 3 | 3 |
| K04 | 9 | 9 | 1 | 1 |
| K05 | 9 | 9 | 2 | 2 |
| K06 | 9 | 9 | 3 | 3 |
| K07 | 9 | 9 | 1 | 1 |
| K08 | 9 | 9 | 3 | 3 |
| K09 | 9 | 9 | 1 | 1 |
| K10 | 9 | 9 | 2 | 2 |
| K11 | 9 | 9 | 1 | 1 |
| K12 | 9 | 9 | 3 | 3 |
| K13 | 9 | 9 | 1 | 1 |
| K14 | 9 | 9 | 3 | 3 |
| K15 | 9 | 9 | 3 | 3 |
| K16 | 12 | 12 | 2 | 2 |
| K17 | 12 | 12 | 4 | 4 |
| K18 | 12 | 12 | 2 | 2 |
| K19 | 12 | 12 | 4 | 4 |
| K20 | 12 | 12 | 4 | 4 |
| K21 | 13 | 13 | 3 | 3 |
| K22 | 13 | 13 | 3 | 3 |
| K23 | 13 | 13 | 1 | 1 |
| K24 | 13 | 13 | 2 | 2 |
| K25 | 13 | 13 | 1 | 1 |

## Next work for the 4 January 2027 external review

1. **Teju** prepares slides 1–6 on the problem, goal, pipeline, input cleanup, dots and skeleton. Use K01 for the main demo. Keep the K02 three-strand view available for questions.
2. **Varun** prepares slides 7–12 on graph construction, path pairing, studio controls, results, limitations and links. Show 25 unique designs separately from 50 route checks and ten photos.
3. **Together** combine and open both PPTX and PDF. Record a two-minute backup with both voices, play it offline and keep laptop, phone and Drive copies. Rehearse twice under 2:30. Each person should explain the other’s code and record five weak answers.
4. Check printing and backup locations. These tasks have no completion evidence yet. Keep the tagged build available. For a blocking defect, capture the symptom and input, reproduce it, review a separate fix and rerun affected checks. Preserve both existing tags.

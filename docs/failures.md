# Kolam AI failure log | Updated 20 Dec 2026

[Evidence index and repeatable checks](proof/19Dec2026/README.md) · This log retains the historical numbering beginning at row 13.
Only real obstructions are listed: what went wrong, the proof, the fix, the result.

## Run history (25 pictures, 500 px wide, speed 40)

| Run | Change | Dots correct | Pipeline OK | Verdict |
| --- | --- | --- | --- | --- |
| baseline | dot area 150 to 4000 | not recorded | 18 = 72% | below the 80% gate |
| after_fix1 | min area 150 to 100 | 24 = 96% | 23 = 92% (strict 22 = 88%) | k17 to k20 fixed. k10 found 10 of 9 (false pass) |
| after_fix2 | max area 4000 to 300 | 21 = 84% | 19 = 76% | BACKFIRED (a guess) |
| after_fix3 | min 120, max back to 4000 | 24 = 96% | 21 = 84% | k10 dots right, k19 broke |
| after_fix4 | spur prune, 15 px | 24 = 96% | 23 = 92% | k22 and k24 fixed |
| after_fix5 | speck drop, 50 px | 24 = 96% | 24 = 96% | k10 passes Lock 1 |
| after_fix6 | min area 100 + duplicate-dot rule | 25 = 100% | 25 = 100% | k19 fixed, k10 dot count right |
| after_fix8 | glue split crossings (5 px) | 25 = 100% | 25 = 100% | k10 path fixed (by eye) |

(There is no after_fix7 in this table: jobs 1 and 2, speed and dot size, were animation polish and did not change detection.)

## Rows 13 to 27

| # | Picture and stage | What went wrong | Cause (and proof) | Fix | Result |
| --- | --- | --- | --- | --- | --- |
| 13 | k17 to k20, dot detection | "No dots found" | Dots were 138 to 145 px, minimum area was 150. `dot_diag k17` showed every dot rejected only by the area test | Fix 1: min area 150 to 100 | k17 to k20 found 12 of 12. Side effect: k10 (row 14) |
| 14 | k10, dot detection | Found 10 dots instead of 9, and the script still said OK | Fix 1 let in a 108 px shape (id 9). `dot_centres k10`: id 9 sits 0 to 1 px from the big centre dot id 6 (649 px), so it is the same dot counted twice | Fix 6: duplicate rule, a small shape whose centre is inside a bigger dot is ignored | 9 of 9 dots, and the extra shape no longer leaves a stray mark |
| 15 | k22, graph (Lock 1) | "Loose line end", stopped | 4 tiny tails at the sharp tips. `spur_diag k22`: walks of 4, 4, 5 and 3 px, each reaching a junction | Fix 4: `prune_spurs`, cut dead-end tails of 15 px or less | Passes. 4 tails cut (log) |
| 16 | k24, graph (Lock 1) | "Loose line end", stopped | 2 tiny tails (top tip, corner hook). `spur_diag k24`: walks of 6 and 2 px | Fix 4: `prune_spurs` | Passes. 2 tails cut (log) |
| 17 | all 25, dot detection | Fix 2 made things worse (pipeline 23 to 19, 3x3 dots 14 to 11) | I guessed that the 649 px shape was a blob and set max area 300. It is the real centre dot, so centre dots were thrown out. `dot_diag` was not run on the other pictures first | Reverted in fix 3. Kept in `docs/proof/` as an honest failed attempt | Lesson: measure on ALL affected pictures before changing a number |
| 18 | k10, dot detection | False pass in fix 1 | See row 14 (10 dots, script counted OK) | Strict count 22 of 25 = 88% instead of 23 | Fixed by row 14 |
| 19 | k19, dot detection (after fix 3) | 0 of 12 dots, "no dots" | Min 120 was above the dots. `dot_diag k19`: 12 shapes of 106 to 112 px, 12x12, roundness 0.94 to 0.99, each rejected only by the area test | Fix 6: min area 100 | 12 of 12. Same size as the k10 false dot (108 px), so size alone cannot tell them apart. Position can (row 14) |
| 20 | k10, skeleton (Lock 1) | "Loose line end", stopped | A stray 2 px skeleton piece floating in the centre. `piece_diag k10`: one piece of 3256 px and one of 2 px. Smallest real piece anywhere is 813 px (k06). The prune cut 0 because the piece is not a tail on a line | Fix 5: `drop_specks`, erase separate skeleton pieces under 50 px | Passes. Only k10 dropped a speck (log line 94) |
| 21 | k10, drawing path | Passes both locks, but the path looked wrong at 2 crossings (under dot 2 of row 1, and the mirror under the centre dot) | Each crossing was split into two junctions 14 px apart, joined by a road of 1 px (`junction_diag k10`: J2 and J3, J8 and J9; the 247 px road between them is the top or bottom loop). In `trace_path.py` a 1 px road gives `k = 0`, so its direction is (0, 0) and `pair_ends` pairs the wrong road ends. `MERGE = 9` does not glue pairs that far apart | Fix 8: `glue_close_junctions`, join two junctions linked by a road of 5 px or less into one junction (degree 6) | Teju watched the k10 animation: good. Log: `junctions merged: 2`, all other 24 pictures 0 |
| 22 | whole pipeline | Locks cannot see a bad path | Lock 1 checks odd degrees and Lock 2 checks closed loops. k10 passed both while the path was wrong | Finger test by eye on the animation | Rule: `closed True` is not the same as right to the eye |
| 23 | Animation | Too fast for a teacher to follow | Default speed was 15 points per frame at 25 fps | Default speed 5, app slider 2 to 20 | Confirmed by Teju (15 Nov): calm. Laptop time to build the GIF for k04 (6835 points): 20.9 s. Cloud: k05 and k10 under 20 s. k04 not timed on the cloud |
| 24 | Animation | Dots had different sizes | Each dot circle used its own measured radius (k10 centre dot 40 px, others 16 px, k19 dots 12 px) | `DOT_R = 9` for every dot (every picture is 500 px wide) | Confirmed by Teju (15 Nov): all dots the same size |
| 25 | Log reading | I read k11's detail block as k10's | `run_all` prints a picture's detail lines BEFORE its `kNN.png OK` line | Read the block that comes before the label | Lesson: check which line a block belongs to |
| 26 | `dot_diag.py` | Prints "Limits: area 150..4000" (old) | The limits are hard-coded in `dot_diag.py` and were not updated | Not fixed yet (low priority). The detector itself is `detect_dots.py`, MIN_DOT = 100 | OPEN |
| 27 | Whole project | The 25 pictures are both test set and tuning set | Dot area, spur 15, speck 50 and glue 5 were chosen on the same 25 pictures | Each choice came from a measurement. The honest statement goes in the report | 100% is not a fair estimate for new pictures |

## Rows 28 to 30 | Photo tests (19 Dec 2026, 12:05 IST)

Original live inputs: 0/10 completed (data/unseen/results.csv). The separate inverted retry does not replace U05. Local regression on 48b4849: 25/25 matched and completed (results/run_all_teju_morning.csv).

| # | Picture and stage | What went wrong | Cause (and proof) | Fix | Result |
| --- | --- | --- | --- | --- | --- |
| 28 | U01 to U07, U09 and U10, graph (Lock 1) | Nine loose-line stops, no GIF | Odd-degree node detected. Blur is unproven. Inverse thresholding selects dark regions, so the floor may become foreground | Tried reversing brightness on U05 only, see row 30. Compare masks before changing code | OPEN. Nine originals stopped |
| 29 | U08, dot detection | No dots detected, 9 expected | Zero candidates accepted before graph building. Which filter rejected the dots is unknown | Inspect the mask and component statistics at 500 px width | OPEN. No GIF |
| 30 | U05 inverted, dots and skeleton | Only centre marked, 1/21. Centre loop absent from skeleton | Screenshot shows one red circle and a missing loop. Small dots below the 100 px² cutoff and a ring mistaken for a dot are hypotheses | cv2.bitwise_not on a copy allowed tracing. Measure areas and inspect centre labels before removal. No code change | OPEN. GIF rated 8/10 by Teju, partial recovery only |

## Rows 31 to 34 | Follow-up to rows 28 to 30 (19 Dec 2026, 12:22 IST)

| # | Picture and stage | What went wrong | Cause (and proof) | Fix | Result |
| --- | --- | --- | --- | --- | --- |
| 31 | U05, dot filtering | Ring counted as a dot | Ring 509 px², centre dot 58 px². Original minimum 100 | Trial area 40 to 150 exclusive, roundness above 0.7 | 20/21 with 5x5 blur |
| 32 | U05, fourth-row middle dot | Dot merged with curve | Component 15,038 px² at 5x5 vs 65 at 3x3 | Trial 3x3 blur | 21/21 visually verified on U05 only |
| 33 | U05, graph | Centre loop missing from replay | Segment 24 skipped with zero ends, loop present in skeleton but absent from path JSON | Test isolated cycles separately | OPEN. Two closed strands still omit a loop |
| 34 | U01 to U10, photo settings | U05 settings failed to generalise | Eight stops. U10 generated a GIF with 17/24 dots | Keep trial isolated and measure each stage before another change | OPEN. 2/10 GIFs, 0/10 fully correct |

### [UNSEEN-10] Photo experiment | 19 Dec 2026, 12:22 IST

Teju tested all ten on 19 Dec. The 18 Dec test mentioned in an earlier handoff did not happen. These web images were new to the project at baseline. Their capture conditions are unverified. The 25 tuning images passed locally and k01 to k13 passed live. Those sets overlap.

| ID | Expected dots | Live original | Experimental dots | Experimental outcome |
| --- | ---: | --- | ---: | --- |
| U01 | 25 | Loose end | 4 | Loose end |
| U02 | 9 | Loose end | 0 | No dots |
| U03 | 13 | Loose end | 2 | Loose end |
| U04 | 24 | Loose end | 0 | No dots |
| U05 | 21 | Loose end | 21 | GIF, 2 closed strands, centre loop missing |
| U06 | 21 | Loose end | 6 | Loose end |
| U07 | 7 | Loose end | 0 | No dots |
| U08 | 9 | No dots | 3 | Loose end |
| U09 | 16 | Loose end | 0 | No dots |
| U10 | 24 | Loose end | 17 | GIF, 3 closed strands, 7 dots missing |

U04 counts 24 white dots, with the coloured centre separate. Original live run: 9 loose-end stops, 1 no-dot stop, 0 GIFs. Experimental local run: 4 loose-end stops, 4 no-dot stops, 2 GIFs, 1 exact dot count, 0 fully correct replays. Loose end means an odd-degree graph node. It does not establish blur.

**U05 diagnostic.** Inversion alone produced a GIF rated 8/10 by Teju but marked the 509 px² ring instead of the 58 px² centre dot. With 5x5 blur, small candidates measured 45–98 px², below the original strict minimum of 100. One was background noise. The fourth-row middle dot touched the curve in the binary mask, forming a 15,038 px² component. The experimental filters gave 20 dots with 5x5 blur, 19 without smoothing and 21 with 3x3 blur. The separated dot measured 65 px². All 21 positions were checked visually.

**Batch settings.** Invert, resize to 500 px wide, use 3x3 Gaussian blur and inverse Otsu thresholding, require 40 < area < 150, 0.6 < width/height < 1.5 and roundness > 0.7. Speed 40. Only isolated copies changed. Both locks stayed active. U05 was used for tuning, so this retry is exploratory.

**Why closure was insufficient.** U05 retained its isolated centre ring in the skeleton. The graph builder skipped segment 24 with zero ends. Neither saved strand visits the ring. U10 closed three strands despite detecting only 17 of 24 dots. The checks validate the paths retained, not coverage of the original drawing.

**Decision.** Defer Photo Mode. Keep the 25-picture pipeline unchanged. Future work: measure dot scale and lighting per image, test isolated-loop handling and evaluate fixed settings on fresh photos. Keep results separate.

**Evidence.** See the [archived experiment tables](proof/19Dec2026/README.md). The original photographs and temporary experiment outputs remain local.

## Rows 35 to 39 | Studio and evidence checks | 19 Dec 2026, 17:33 IST

| # | Picture and stage | What went wrong | Cause (and proof) | Fix | Result |
| --- | --- | --- | --- | --- | --- |
| 35 | Studio layout | Header pushed the uploader off screen | Empty CSS first, then a 240 px motif with 52 px vertical padding | Compact K24 brand and two-column workspace | Teju approved the revised direction. See the mobile follow-up below |
| 36 | Animation download | Original download differed from the player and looked soft | Legacy blue GIF, then a 500 px canvas export | Reuse drawing function at 1280 × 960 with changed rectangles | Synthetic seven-frame GIF decoded with expected timing and pixels. See first-phone playback below |
| 37 | Explore to Stages | Unused GIF delayed the interactive flow | K24 with and without server GIF, 5.512 s vs 0.344 s | Optional server GIF and deferred overlays | Same path data, old default retained |
| 38 | Valid uploads after update | UI incorrectly suggested a clearer picture | Server log showed TypeError for unexpected render_gif argument on a stale function | Restart, signature check, compatible fallback and accurate internal error | Teju confirmed recovery. 25 Upload and 25 Gallery cases passed |
| 39 | Test report | Playback CSV showed zero strands | Counter sampled after reset, although drawing assertions ran before it | Count at completion and rerun saved player scripts | 50/50 counts match the application CSV |

Evidence: [Local studio regression](proof/studio-a010039/README.md). This covers the development set and simulated playback. Deployment and phone checks followed on the integrated build.

### Earlier K02 observations | 19 December

The morning live record in docs/retest_teju.md says one strand for K02. Both local routes and the saved path show three. All three records agree on nine dots. Preserve the observations. See row 41 for the live repeat. The cause is unknown.

The local `main_integration_01` run on `a610c8b` again reported nine dots and three closed strands for K02. The five live designs did not include K02. The separate desktop comparison followed on 20 December.

## Integration and recovery | 20 Dec 2026

| # | Stage | What happened | Evidence | Resolution | Result |
| --- | --- | --- | --- | --- | --- |
| 40 | Merging the Upload panel | Git stopped at two conflicts in `app/app.py`. | The file uploader and preview blocks in `5223081` overlapped the camera changes in `e5a94bd`. | Retained the camera toggle, file fallback and preview hint in both affected sections. Kept the incoming graph metrics and About privacy text. | Resolved in `a610c8b`. K01 camera recognition and subsequent file upload passed on the first phone. |

### Safety checks and test coverage

The [six manual input checks](bad_input_retest_teju.md) ran on `e95b161`. The app rejected an unreadable PNG, two images with no detected dots and a large image with a loose line end. The blurred and dark examples completed. K01 played after all six attempts in the same session. No matching temporary files remained after the K01 and tiny-image cleanup checks.

The automated test named `test_fake_png_rejected` supplies a valid PNG of a dot grid. It checks pipeline rejection. The manual fake-file check provides the evidence for rejecting text renamed to PNG.

### Follow-up on rows 35 and 36

The [first-phone report](final_retest_teju.md) confirms that the live layout was usable and the downloaded GIF played. All five sampled designs passed. The separate local regression matched dot counts and completed with closed strands on all 25 known designs. These results do not resolve the unseen-photo limitations in rows 28 to 34.

The [second phone](final_retest_varun.md) passed without a reported blocker. Teju confirmed the overall result. Detailed device observations remain unavailable.

## 20 December follow-up

| # | Symptom | Investigation | Disposition |
|---|---|---|---|
| 41 | K02 strand counts disagreed across earlier reports | Live Gallery and local upload now both returned three. | No change. Cause unknown. Keep the original one-strand record. |
| 42 | Local verification initially failed before collecting results | File permissions prevented pytest from returning to its directory. AppTest resolved a relative path beside the harness and its session wrapper lacked filtered_state. | Reran from the checkout with access, used an absolute app path and read output through the session key. Five tests passed and 37 observations were logged across 25 designs, six inputs and six recoveries. These were test setup issues. |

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

## Release disposition

**Feature freeze approved on 20 December 2026.** Teju confirmed that Varun’s second phone passed without blocking issues and that both teammates approved the build. The team published [day1-done](https://github.com/tejasree0906-git/KolamAI/tree/day1-done) and [v2-review](https://github.com/tejasree0906-git/KolamAI/tree/v2-review). Both resolved to [446e017](https://github.com/tejasree0906-git/KolamAI/commit/446e017d89c859a4d2b0c9983270a61fe8b46ebc), matching main at publication. The earlier recovery tag safety-before-day2 remains at 48b4849. The freeze is a team agreement. Branch protection was unchanged.

The photo failures in rows 28–34 remain unresolved. [Full release evidence](release_20Dec2026.md)

# Kolam AI — Final integration and mobile test report

**First phone passed. [Second phone passed](final_retest_varun.md).** Tejasree E completed the checks below against the [live application](https://kolam-ai.streamlit.app). The integrated source revision on `main` was [a610c8b](https://github.com/tejasree0906-git/KolamAI/commit/a610c8b4419f24567e792accbbec77f131abc65a).

## Integration and local regression

The merge preserved camera capture, the graph metrics and the About privacy text. All three features were visible on the live site.

| Check | Result |
|---|---|
| Python syntax for the app and pipeline | Passed |
| Automated tests | 5 of 5 passed |
| Expected dot counts on known designs | 25 of 25 matched |
| Full pipeline runs | 25 of 25 completed |
| Pipeline reported all strands closed | 25 of 25 designs |

The local regression run was `main_integration_01`. Its CSV and console log remain local. These checks cover the known dataset. A closed path can still omit part of a drawing.

## First-phone checks

| Check | Observed result |
|---|---|
| Mobile layout and navigation | The site loaded and the controls were accessible. |
| Gallery and Stages | K01 opened and all five stages were visible. |
| Player | Play, pause, resume, replay, speed, seeking and both step controls worked. |
| GIF export | The downloaded GIF played on the phone. |
| Camera | The phone captured K01 and the app recognised the design correctly. |
| File upload after camera use | Normal upload worked after switching off the camera. |

## Five live Gallery designs

Tejasree confirmed that each design loaded, showed the expected dot count and completed its animation without freezing or showing an error.

| Design | Expected dots | Result |
|---|---:|---|
| K03 | 9 | Passed |
| K11 | 9 | Passed |
| K17 | 12 | Passed |
| K22 | 13 | Passed |
| K25 | 13 | Passed |

## Earlier evidence and limits

The [six bad-input tests](bad_input_retest_teju.md) passed on `e95b161`. K01 worked after every case. Those results predate the merge. The earlier [K01–K13 manual report](retest_teju.md) is separate from this live sample.

The K01 camera result covers one capture. Lighting, blur and perspective can affect other photos. Independent checks of graph counts and path lengths remain outstanding.

## Joint sign-off

**Feature freeze approved on 20 December 2026.** Teju confirmed that Varun’s second phone passed without blocking issues and that both teammates approved the build. The team published [day1-done](https://github.com/tejasree0906-git/KolamAI/tree/day1-done) and [v2-review](https://github.com/tejasree0906-git/KolamAI/tree/v2-review). Both resolved to [446e017](https://github.com/tejasree0906-git/KolamAI/commit/446e017d89c859a4d2b0c9983270a61fe8b46ebc), matching main at publication. The earlier recovery tag safety-before-day2 remains at 48b4849. The freeze is a team agreement. Branch protection was unchanged.

[Final checks and recovery results](release_20Dec2026.md)

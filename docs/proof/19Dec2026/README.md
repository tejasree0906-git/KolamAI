# Kolam AI | Evidence for 19 December 2026

> Historical test record. See the [20 December review](../../release_20Dec2026.md) for the later K02 comparison, recovery checks, phone sign-off and release tags. Original results below retain their test dates.

The studio checks cover [revision a010039](https://github.com/tejasree0906-git/KolamAI/commit/a010039). They measure whether known drawings survived the interface changes. The photo trial answers a separate question about unfamiliar inputs.

| Check | Outcome | Evidence |
|---|---|---|
| Morning local run on 48b4849 | All 25 counts matched and all 25 runs completed with closed strands | [Baseline](baseline.csv) |
| Manual live check | Teju recorded 13 passes on K01–K13. Verify K02 again because the live notes say one strand and the local records say three. | [Observations](../../retest_teju.md) |
| Uploaded PNGs and gallery selections | 25/25 per route. Both routes returned identical stage images and matched saved paths. | [Report](../studio-a010039/README.md) and [route results](../studio-a010039/results.csv) |
| Player simulation | All 50 payloads passed control and drawing-command checks at the tested sizes. Browser appearance and real downloads need separate review. | [Player checks](../studio-a010039/playback.csv) |
| Unseen photos, original settings | 9 graph stops and 1 no-dot stop. No complete replay. | [Original observations](photos-original.csv) |
| Same photos, experimental settings | U05 omitted a loop. U10 detected 17/24 dots. Two GIFs generated, zero fully correct. | [Trial](photos-trial.csv) and [failure analysis](../../failures.md) |

The manual checks overlap the 25 development designs. The second photo run used settings chosen with U05. Keep these results separate. Third-party photographs are excluded. The photo records preserve observations, but rerunning that trial requires the original inputs.

## Repeat the studio checks

Use an isolated checkout with project dependencies, Streamlit AppTest and Node.js. Confirm the 25 source PNGs, data/labels.csv and results/path_k01.json through path_k25.json are present. From the repository root run the following PowerShell commands. Use a fresh validation folder for each run.

```powershell
python -X utf8 docs/proof/19Dec2026/regression50.py
Push-Location docs/proof/19Dec2026
node check50.js
Pop-Location
```

Inspect validation/results.csv and validation/playback.csv. Require 50 unique route/design pairs in each, matching strand counts and all PASS values. A successful process exit alone is insufficient. The validation folder contains temporary player payloads and stays out of Git. Timings vary by machine. Check both routes in the deployed browser before release.

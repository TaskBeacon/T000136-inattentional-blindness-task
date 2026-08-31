# Parameter Mapping

## Mapping Table

| Parameter ID | Config Path | Implemented Value | Source Paper ID | Evidence (quote/figure/table) | Decision Type | Notes |
|---|---|---|---|---|---|---|
| procedure | task.total_trials/total_blocks |9/3, targets3/6/9 | MACK_ROCK_1998 | New School Table1 | reference-aligned | Only3 is unannounced |
| cross | timing.cross_duration |.2s | MACK_ROCK_1998 | Chapter1 section4 | exact | Requested software duration |
| mask | timing.mask_duration |1.5s | MACK_ROCK_1998 | Chapter1 section4 | exact | Later replication500ms not imported |
| fixation | timing.fixation_duration |1s | KREITZ_2015 | IB Cross methods | supporting | Dot, no target preview |
| geometry | task.length_pairs |192/180,192/168,180/168px | MACK_ROCK_1998 | Variable unequal arms | inferred | Uncalibrated pixel adaptation |
| square | assets/displays |20px gray128, center±64px | MACK_ROCK_1998;KREITZ_2015 | Quadrant object; gray square | inferred | Not matched retinal geometry |
| response | task.*_keys |F/J;1/2;1–4 | MACK_ROCK_1998;KREITZ_2015 | Primary and posttrial reports | inferred | Chinese keys and four options |
| deadline | timing.report_duration |30s | MACK_ROCK_1998 | Posttrial report | inferred | Timeout remains missing |
| ITI | timing.intertrial_duration |.5s | MACK_ROCK_1998 | Discrete trials | inferred | No feedback |
| assignment | task.overall_seed |136031+ID | MACK_ROCK_1998 | Randomized quadrant | inferred | PythonRandom parity |
| eligibility | subinfo_fields.prior_exposure |no/yes/unknown+durable marker | MACK_ROCK_1998 | Naive participants | inferred | Repeats and diagnostics ineligible |

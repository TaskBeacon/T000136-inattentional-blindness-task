# Task Logic Audit — T000136

Written 2026-08-31 before task implementation, directly from Mack & Rock's public Chapter 1 (PSYCHE 5(3), 1999), section 4, Figure 2 and Table 1. The supplied MIT Press book landing page returned an internal error; the authors' chapter is the primary methods text. No unrelated task logic is reused.

## 1. Paradigm Intent

Inattentional blindness: report cross-arm length while a previously unannounced gray square occurs once. Compare its awareness, forced-choice identity and location with subsequent explicit divided- and full-attention controls. One person contributes at most one eligible unexpected-object trial; repeated demonstrations and synthetic diagnostics are not naive-participant evidence. No pilot rates, norms, clinical inference, eye-position verification or physical calibration are claimed.

## 2. Block/Trial Workflow

New School order, nine trials: baseline x2 then critical; divided_baseline x2 then divided_target; full_baseline x2 then full_target. The first instruction describes only fixation and line-length discrimination. After the critical questionnaire, explicit instructions introduce the divided-attention condition. Before the last three trials, instruct participants to ignore line length and attend to anything else while maintaining fixation. No anticipatory target wording, target preview, practice target, or performance feedback before the critical trial. Full-attention baseline trials require no cross judgment. No repeat/retry of the critical trial.

The task uses a precompiled label schedule passed to BlockUnit.generate_conditions(order='sequential'). This is required to enforce one critical trial and the irreversible expectation transition, not achievable by freely shuffled condition weights. Condition labels encode condition kind, ordinal, horizontal/vertical pixel lengths, target quadrant (0 when absent), and target presence. Randomness uses Python random.Random(overall_seed + numeric subject_id), choosing size pairs and orientation/quadrants BEFORE trials. Web uses public PythonRandom with identical draws. First two orientations are opposite, randomized in order (inferred engagement safeguard). No hidden randomness in run_trial. Weights are null because the exact schedule owns counts. No adaptive controller.

All trials: fixation (1000 ms) -> cross display (200 ms; square only at trials 3/6/9) -> circular black/white pattern mask (1500 ms). Trials 1–6 then cross_report (F horizontal/J vertical, max30 s). Target trials then awareness (1 yes/2 no, max30 s) -> identification (1 square/2 circle/3 triangle/4 diamond, max30 s; guess even if not noticed) -> localization (1 upper-left/2 upper-right/3 lower-left/4 lower-right, max30 s). Intertrial blank500 ms. Trials7/8 skip all reports. Trial9 skips cross_report but includes the three target questions. Timeout advances and logs omission; it is never silently interpreted as no awareness or evidence of blindness.

## 3. Condition Semantics

baseline: cross only, judge longer arm. critical: same cross task plus first gray square in a randomly selected quadrant. divided_baseline: cross only after explicit target instruction. divided_target: cross plus expected square, primary judgment then questions. full_baseline: cross only, ignore line lengths. full_target: cross plus expected square, questions without primary judgment. All participant wording is in YAML; condition tokens never appear on participant screens. Target shape remains square across phases; quadrant is independently drawn for each target trial.

## 4. Response and Scoring Rules

Keys and option maps are config-defined. Primary correctness is whether F/J matches the geometrically longer arm; missing response gives null correctness. Awareness is reported yes/no independent of forced-choice accuracy. Shape/location accuracies remain separate (4-alternative chance level .25 each) and guesses are not promoted to conscious noticing. A supplementary operational noticing criterion requires yes AND either shape or location correct (Kreitz et al., 2015); null if any required response missing. Its complement is only a descriptive reported-noticing criterion, never a diagnosis. No reward, adaptive thresholds, or performance feedback. Full-attention success is a perceptibility control, not a repeated IB estimate. Summary preserves one critical observation and the full-attention outcome separately.

Human registration asks neutral prior participation/reading status. Same-ID completed or aborted starts are recorded durably before stimuli. Subsequent starts are demonstrations and naive_eligible=false; no retry restores eligibility. Synthetic QA/sim always diagnostic=true and naive_eligible=false. Unknown self-report is ineligible. A task cannot prove real-world naivety or prevent new IDs/storage clearing. Researchers must screen participants and keep README/catalog/flow diagrams away before testing.

## 5. Stimulus Layout Plan

Native and web use identical generated 512x512 PNGs, displayed at512 logical pixels without scaling. White screen; black cross centered at[0,0], stroke3px, paired lengths192/180,192/168,180/168px. Gray square20x20px, center at quadrant coordinates ±64px on both axes, square/cross ratio20/192; no fixation dot is superimposed on cross. Fixation is centered black dot6px. Mask is a384px diameter circular aperture of deterministic black/white 8px noise cells on white, covering all stimulus positions. Images are authentic geometric task materials, not imagegen replacements. Pixel sizes are deliberately an uncalibrated adaptation of original angular sizes (cross2.7–4.5deg; critical within2.3deg), not a claim of reproducing retinal angles.

Report text is centered, SimHei24px, width900px, explicit line breaks; all option text in one stimulus, separated by lines. Instructions SimHei26px, width1000px with explicit breaks. Minimum display960x640. All images preload/decode before participant timing. Geometric PNGs use fixed byte-identical material in T/H; production URLs must be static discoverable mappings. No media autoplay.

## 6. Trigger Plan

Mock behavioral driver. Experiment start1/end99; fixation10; cross20; mask30; cross_report40; horizontal41/vertical42; awareness50; yes51/no52; identification60; localization70; option responses61–64 and71–74; omission89; intertrial90. StimUnit owns onset, response and timeout events. No physical trigger timing claim.

## 7. Architecture Decisions (Auditability)

main handles mode configuration, neutral registration, exposure bookkeeping, image preload, instructions, three blocks, native BlockUnit scheduling and export. run_trial is a thin StimUnit orchestration with public get_state response access and next_trial_id identity. utils owns only exact ordered condition planning/decoding, scoring, summary and task-specific prior-exposure policy. Stimulus generation is an offline deterministic materials script. No private runtime calls, manual rendering loop or app shell. Public native baseline43e52fb; web baseline91d0537. No shared framework patch anticipated.

## 8. Inference Log

Original source:200 ms cross,1500 ms mask, one unannounced critical, New School3+3+3 order, variable line lengths, randomized quadrant and attention instructions. Supporting source Kreitz et al.2015 supplies gray square and independent awareness/identification/location reasoning; its staircase,79% criterion,10 practice trials,500ms mask and near/far manipulation are NOT imported. Inferred adaptation: pixel geometry,3 size pairs, fixation1000ms, blank500ms,30s response limits, Chinese/key localization, four shape options, balanced first-two orientations, PNG noise realization and no-response baseline full-attention trials. Participant naivety bookkeeping is implementation policy. Exact angular and timing apparatus replication requires separate measured geometry, display/refresh validation and ethics-approved recruitment/debriefing.

Source conflict note: Chapter1 prose specifies1500ms mask but Figure2 depicts500ms mask and1500ms fixation. This implementation explicitly selects the prose1500ms mask. Fixation1000ms is an inferred adaptation informed by the later replication, not an exact, conflict-free reconstruction.

Control-question wording adaptation: only the critical awareness question refers to something absent on earlier trials. Divided/full controls ask whether another shape was seen, without novelty wording, because the square is now familiar. Both versions are config-defined and preserve yes/no semantics.

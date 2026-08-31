Use case: infographic-diagram
Asset type: TaskBeacon task flow diagram
Primary request: Create a clean scientific task-flow timeline collection. Landscape2048x1536 preferred, crisp text. Reserve completely blank top18% for later branding. Do NOT draw title/subtitle/logo/TaskBeacon.

Task: Inattentional Blindness Task
Construct: visual attention / unexpected-object awareness
Rows/conditions:
- Baseline (trials1–2): cross only, primary line judgment, no awareness questions.
- Critical (trial3): first unannounced gray square with cross; primary then three separate probes.
- Divided (trial6): expected square; primary then same three probes. Note “Trials4–5: cross only”.
- Full attention (trial9): ignore line length; three probes without primary judgment. Note “Trials7–8: cross only, no report”.

Timeline phases:
- Baseline: Fixation(1000ms; centered tiny black dot) -> Cross(200ms; centered unequal thin black cross, NO square) -> Mask(1500ms; dense random black-white8px cells) -> Line report(30s max; “Longer line?” and “F horizontal / J vertical”).
- Critical: Fixation(1000ms; dot) -> Cross + square(200ms; cross and gray square upper-right) -> Mask(1500ms; noise) -> Line report(30s max; “Longer line?” “F / J”) -> Awareness(30s max; “Anything new?” “1 Yes / 2 No”) -> Shape(30s max; “1 Square 2 Circle” “3 Triangle 4 Diamond”) -> Location(30s max; “1 UL 2 UR” “3 LL 4 LR”).
- Divided: Fixation(1000ms) -> Cross + square(200ms; square lower-left) -> Mask(1500ms) -> Line report(30s max; F/J) -> Awareness(30s max; “Other shape?” “1 Yes / 2 No”) -> Shape(30s max; same four options) -> Location(30s max; same four locations).
- Full attention: Fixation(1000ms) -> Cross + square(200ms; square upper-left) -> Mask(1500ms) -> Awareness(30s max; “Other shape?” “1 Yes / 2 No”) -> Shape(30s max; same four options) -> Location(30s max; same four locations). NO Line report in full attention row.

Visual requirements:
- White background, gray outlined participant-screen boxes with white interiors, thin arrows, clear row separation, restrained color on condition labels only.
- Exactly one row per representative trial type and3–7 snapshots per row. Phase names above screens, compact timing below.
- All stimulus snapshots represent a256x256px CENTER CROP of real512x512px images. Exact ratios: horizontal cross192px(75% panel width), vertical168px(65.625% panel height),3px stroke(1.17%); centered. Square20x20px(7.8125% panel side), gray128, its CENTER64px(25% panel side) away from center in each axis. Square must be small and entirely separate from cross arms. Fixation dot6px(2.34% panel side). No fixation dot during cross. Crop mask is dense RANDOM noise, not checkerboard; no border circle inside crop.
- English text is a translation of Chinese response screens. Do not draw labels inside stimulus snapshots.
- Put between first two rows one compact note “Only trial3 is unannounced”. Before divided row note “Then: attend to cross AND other shapes”. Before full row note “Then: ignore line length”. These are explanatory notes OUTSIDE screen boxes.
- Footer: “All trials end with500ms blank. Guess shape/location even if nothing was noticed.”
- Footer: “Stimulus views:256x256px central crops; cross192x168px; square20x20px.”
- Footer: “Researcher diagram — keep hidden before first participation. Synthetic repeats are software checks.”
- Leave entire top18% clean white, with no text or graphics.

Accuracy constraints:
- No extra phases, no feedback/rewards, no task title, construct subtitle, logo, watermark, decorative scenes, participants or devices.
- Preserve exact phases, durations, probe order and branch omission.
- Do not place square on baseline. Do not place primary report in full attention.
- Square size MUST be10.4% of horizontal cross length, never enlarged for salience.

Style: TaskBeacon scientific infographic, crisp vector-like raster, legible labels and generous organized spacing.

Revision request round2: Keep the four-row phase sequence, exact timing, options and omissions. Fix white background (purewhite, no gradients/shadows) and stimulus geometry. Every stimulus snapshot MUST be square, with exact cross horizontal:vertical ratio192:168 (nearly equal, vertical87.5% of horizontal), square side10.4167% of horizontalcross length; do not shorten vertical tohalf. Target center offset33.333% of horizontal line length in both axes. Use attached actualcanonicalcrossimage as the stimulus shape/color reference. Preserve completelyblank top18% header. Use2048x1536px landscape4:3 layout so7squarepanels fit. Do not add any branding or title.

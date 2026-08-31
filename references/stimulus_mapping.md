# Stimulus Mapping

## Mapping Table

| Condition | Stage/Phase | Stimulus IDs | Participant-Facing Content | Source Paper ID | Evidence (quote/figure/table) | Implementation Mode | Asset References | Notes |
|---|---|---|---|---|---|---|---|---|
| `baseline` | fixation/cross/mask/report | fixation,cross_H_V_0,mask,cross_prompt | Central dot; unequal black cross; noise mask; line judgment | MACK_ROCK_1998 | Section4/Table1 | Original geometric PNG and config text | assets/displays/*.png | Pixel adaptation |
| `critical` | cross/probes | cross_H_V_Q,three probe prompts | Unannounced gray square with cross, then awareness/identity/location | MACK_ROCK_1998;KREITZ_2015 | One critical trial and posttrial probes | Original PNG/config text | assets/displays/*.png | Only trial3, never repeated as naive |
| `divided_baseline` | cross/report | cross_H_V_0,cross_prompt | Cross only after explicit divided attention instruction | MACK_ROCK_1998 | New School Table1 | Original PNG | assets/displays/*.png | Expected-target state |
| `divided_target` | cross/probes | cross_H_V_Q,three probe prompts | Expected square, line judgment then probes | MACK_ROCK_1998 | New School Table1 | Original PNG/config text | assets/displays/*.png | Trial6, independent quadrant |
| `full_baseline` | cross/mask | cross_H_V_0,mask | Ignore cross line lengths; no report | MACK_ROCK_1998 | New School Table1 | Original PNG | assets/displays/*.png | No-response filler inferred |
| `full_target` | cross/probes | cross_H_V_Q,three probe prompts | Attend to square, no line judgment, answer probes | MACK_ROCK_1998 | Full-attention control | Original PNG/config text | assets/displays/*.png | Trial9, independent quadrant |

All images512x512 displayed at512 logical pixels. Square20px center±64px; unequal lines192/180,192/168,180/168px,3px stroke. Mask diameter384px,8px noise cells. Chinese shape names are square/circle/triangle/diamond. Original materials, no paper figures copied. Intrinsic dimensions/hashes/400 gray pixels are checked. Imagegen is for the explanatory flow figure only.

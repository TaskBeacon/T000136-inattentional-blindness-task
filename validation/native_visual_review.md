# Native visual review

Actual ordinary human initialization produced1280x800 screenshots with synthetic form input. Agent viewed instruction, identification and cross+square images: all text legible, no overlaps; neutral first instruction; square occupies20x20px at(+64,+64); cross192x168px matches material. Parent independently viewed instruction/cross/mask/shape and checked the512x512 crop against canonicalPNG pixel-for-pixel. No participant data or hardware visual-angle calibration. Captures are staged separately, not taken inside measured200ms trials.

Initial human startup failed on cp1252 printing a Chinese output path, after real semantic canaries passed. Initial log preserved; internal task_name now neutral ASCII while participant_title and instructions remain Chinese. Separate actual startup retry passed. Future Python commands use-Xutf8.

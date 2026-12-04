# Acceptance criteria

Five targets for what "working" means, written before any model was trained.
Each one has to hold on all three training seeds (42, 7, 2024). The test split
is about 30 posts, so every target is reasoned in posts, not just percentages.

If a target turns out to be unmeasurable, the revision goes underneath it and
the original stays. A missed target is not lowered; it stays as written and
gets diagnosed.

---

## 1.

Accuracy is at least 0.60 on each seed and at least 0.10 above that split's majority-class baseline. On seed 42, it must also be at least 0.10 above the zero-shot baseline.

**Why this target:** The reading sample has many detailed security comments, so a majority-class guesser may score well. Its accuracy is just the largest label share on each split, so I can compare against it on all three. The existing zero-shot baseline scores only the seed-42 split. With about 30 posts, a 0.10 margin represents roughly three more correct predictions.

---

## 2.

`technical` F1 is at least 0.65 on each seed and at least 0.05 above the always-technical guesser's `technical` F1 on that split.

**Why this target:** Technical comments are common in the sample, so an always-technical guesser could have a high F1. For example, with a 50% technical share, its F1 is about 0.67; beating it by 0.05 makes this my strictest target. R18 also shows how a comment about a technical topic can still be an argument.

---

## 3.

`argument` F1 is at least 0.55 on each seed.

**Why this target:** `argument` is a broad label and may be large, so I'm not treating it as a small class. It includes varied claims, such as R23's incentive argument and R25's premise critique. Its variety and overlap with technical comments make consistent labeling difficult, so 0.55 is a modest floor rather than a target justified by low label count.

---

## 4.

`reaction` F1 is at least 0.60 on each seed.

**Why this target:** Reactions such as R10 and R28 are brief, repeated forms, which may give the model a useful style signal and justify a higher floor. That floor is still exposed to the same jumpiness: if a split contains about five reactions, one prediction can move F1 substantially.

---

## 5.

On each seed's test split, the predicted count for each label is at most one post away from its true count.

**Why this target:** With about 30 test posts, one post is roughly 3.3 percentage points; two are roughly 6.7. I intend this as a tight check on predicted mix, not a measure of correct individual predictions; accuracy and F1 cover that.

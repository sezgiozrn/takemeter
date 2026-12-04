# Acceptance criteria — TakeMeter

Five criteria that say what "working" means for this classifier, written in
unit 5 **before** anything was trained.

**All five are yours this time.** None are given. You've had two projects of
practice.

An acceptance criterion names a number. *"The model is accurate"* is an
opinion. *"Every label has an F1 of at least 0.60 on the held-out set"* is a
criterion.

Under each, write a sentence or two on **why that number**. A reason that says
something about your data or your taxonomy earns credit — *"I picked 0.60 F1
for `reaction` because it's my smallest label and I only have about 50
examples of it"*. A reason that could be attached to any project does not.

> Missing your own targets next unit costs you nothing. Setting a target so
> easy you can't miss it does.

---

## Pick numbers you can defend

Not numbers that sound impressive. Three labels means a coin-flip guesser gets
about 33%, so a target of 0.40 is barely a target. Your number should sit
somewhere you'd honestly call useful.

**Cover at least three of these five areas.** They're here as prompts, not as a
form to fill in — a criterion that fits none of them is fine if it names a
number.

| Area | A question it could answer |
|---|---|
| Overall accuracy | How often does it need to be right to be worth using? |
| Per-label performance | Is one label allowed to be much worse than the others? |
| Balance | How lopsided can your label counts get before it's a problem? |
| Consistency | If someone else labelled the same posts, how often should you agree? |
| Confidence | Should a confident prediction be right more often than an unsure one? |

Two things worth knowing before you pick numbers, because both will affect
whether you hit them:

- **Your smallest label will have the jumpiest score.** If a label has 50
  examples, about 8 land in the test split. An F1 computed on 8 examples moves
  a lot between seeds. A target for that label should be looser than one for
  your biggest label, and saying so is a good reason.
- **Unit 6 tests across three seeds, and the target has to hold across all
  three.** A target of 0.65 against results of 0.71, 0.62, 0.68 is a **miss**.
  Pick with that in mind — it is stricter than it first sounds.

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

---

<!-- ─────────────────────────────────────────────────────────────────────────
     UNIT 6 — read this before you change anything above.

     If a criterion turns out to be BROKEN rather than merely unmet, you can
     revise it, and that earns credit. But never delete or edit the original
     line. Add the revision underneath, like this:

         ## 2. Every label performs acceptably

         The model performs well on all labels.

         **Why this target:** ...

         > **Revised in unit 6:** Every label has an F1 of at least 0.60 on
         > the held-out set.
         >
         > **Why revised:** "performs well" gave me nothing to check. I
         > couldn't produce a verdict from it at all.

     That's a revision because the criterion couldn't be MEASURED.

     Lowering a target because you missed it is not a revision, and it costs
     you the point:

         ✗ "Overall accuracy of at least 0.65" → "at least 0.55", because
            0.65 turned out to be optimistic for 200 examples.

     A number you missed stays where it is, gets diagnosed, and gets a fix
     attempted. That's where the points are.
     ───────────────────────────────────────────────────────────────────────── -->

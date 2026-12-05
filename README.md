# TakeMeter

A small text classifier for Hacker News comments on security stories. It sorts
each comment by what it mainly contributes: a checkable technical mechanism
(`technical`), a broader judgment or recommendation (`argument`), or a
quick reaction (`reaction`).

**Question:** in security threads, how much of the discussion actually
explains how something works, and can a fine-tuned small model tell that apart
from opinion better than a zero-shot model reading only the label definitions?

**Status:** labels and acceptance criteria are written. Labeling 200 comments,
training, and evaluation are next. No results yet, so nothing below claims any.

---

## Data

- **Source:** public Hacker News comments, pulled with `fetch_hn.py` from the
  Algolia HN API. Queries cover vulnerabilities, CVEs, exploits, breaches,
  ransomware, supply chain attacks, prompt injection and AI security.
- **Filter:** stories from the last 365 days with 30+ comments, up to 10
  comments per story.
- **Pool:** 400 comments from 40 stories in `data/hn_pool.csv`
  (`id, story_title, url, text`). Usernames are dropped; only the text is kept.
- **Reading sample:** 40 random comments in `data/reading_sample.md`, read
  before writing any labels. R-numbers below refer to it. Notes from that
  reading are in `notes/distinctions.md`.
- **Labels:** `labels.csv` (`text, label, note`), 200 comments, labeled by hand.
  Not filled in yet.

---

## Labels

Three labels, written after reading 40 comments from HN security-story threads
(`data/reading_sample.md`; R-numbers below refer to it).

### `technical`

**Definition:** A comment whose main contribution explains a checkable security or software mechanism, or gives a specific technical control with enough detail to identify its target and effect. Merely mentioning a technical setting as the subject of criticism does not qualify.

**Example 1 (R20):** explains that user namespaces don't stop the page-cache corruption but do block root on the host, which turns a one-line exploit into real work.
> Nowhere in the article is mentioned user namespaces completely mitigate the vulnerability, page cache corruption still happens but not being able to obtain root in the target host increases the attack vector to more than just a one liner [...]

**Example 2 (R14):** explains how a carrier's reassignment of a phone number can undermine password recovery, then recommends not relying on password reset as the only login path.
> But the phone number you have is not 100% in your control. I had AT&T flub something and I lost my number and they assigned me a new one [...] Granted its unlikely but I would still use defense in depth and not have password reset be my only login method.

### `argument`

**Definition:** A comment whose main contribution is a general evaluation, explanation, or recommendation about a product, organization, policy, or consequence. It can be one sentence; length alone doesn't determine the label. Generic security advice without a specified target or context goes here.

**Example 1 (R23):** challenges whether a company taking all the risk should also receive all the rewards.
> Cool. If they're taking literally all of the risk, should they get literally all of the rewards? Nothing for shareholders, nothing for employees? Or do you want capital liability for less than complete benefit?

**Example 2 (R25):** reframes the premise around how widely shared commercial toolkits affect the likelihood that others can find a bug.
> You are misrepresenting the premise. The premise is "if you found a bug with a COTS toolkit, others using the same toolkit may also find this bug easily". [...]

### `reaction`

**Definition:** A comment whose main contribution is an immediate expression, quip, acknowledgment, or moderation response, without a substantive claim or concrete technical question. A bare link with no explanatory text also goes here.

**Example 1 (R10):**
> "left-justify" absolutely slayed me :)

**Example 2 (R28):**
> Thank you bearsyankees for keeping us informed.

### The hardest boundary

**Which two labels:** `technical` vs. `argument`

**The decision rule I used every time:**
First identify the comment's main contribution. Then ask whether its technical detail explains a system, attack, or control, or specifies a control's target and effect. If so, use `technical`. If the detail is only the subject of a critique, or the support is economic rather than technical, use `argument`. A generic imperative such as "rotate your keys" is `argument`; a targeted instruction such as "rotate the production signing key after suspected exposure and revoke the old key" is `technical`.

R18 shows the trap from the other side: it talks about exploit reproducers, but its main contribution is a recommendation about disclosure practice, so it is `argument`.

Price examples follow the same line: "SMS 2FA is basically theater. SIM swaps cost like $50" uses the SIM swap attack vector as technical support, so it is `technical`; "Bug bounties pay $500 for something a broker will buy for $50k" uses prices to explain a financial incentive, not a mechanism or control, so it is `argument`.

**Questions and links:** a concrete technical question (version, mechanism, scope) is `technical`, even unanswered; a rhetorical question advancing a judgment is `argument`; a purely conversational question is `reaction`. A bare link is `reaction`; a link with text is labeled by the text's main contribution.

### Boundary stress test

Eight invented posts written to sit on the boundaries, labeled with the rules above before any real labeling:

| ID | Post | Label | Why |
|---|---|---|---|
| S1 | "SMS 2FA is basically theater at this point. SIM swaps cost like $50 on Telegram." | technical | The SIM swap attack vector supports the claim about SMS 2FA. |
| S2 | "Every 'AI agent' demo I've seen gives the agent full repo write access. Nobody would give an intern that on day one." | argument | The main contribution critiques demo practices; repo write access is the subject of criticism, with no technical consequence explained. |
| S3 | "Does this affect 5.15 LTS kernels or only 6.x?" | technical | Asks for a specific kernel version scope. |
| S4 | "Rotate your keys. Seriously. Today." | argument | Generic advice: it names no key, target, or context. |
| S5 | "The CVE says 'requires local access,' which in a CI runner context means anyone who can open a PR. That's not low severity." | technical | Explains how CI runner access changes the meaning of "local access." |
| S6 | "LastPass again lol. At what point is staying a choice?" | argument | The rhetorical question advances a judgment about users choosing to stay. |
| S7 | "Bug bounties pay $500 for something a broker will buy for $50k. Of course people sell to brokers." | argument | The figures support an economic claim, not a technical one. |
| S8 | "This is why you pin your dependencies to hashes, not version ranges." | technical | Names a specific dependency control and the alternative it replaces. |

---

## Acceptance criteria

Five targets, written before training, each required to hold on all three
seeds. Full reasoning in [`criteria.md`](criteria.md).

| # | Target |
|---|---|
| 1 | Accuracy ≥ 0.60, and ≥ 0.10 above the majority-class baseline on that split (and above zero-shot on seed 42) |
| 2 | `technical` F1 ≥ 0.65, and ≥ 0.05 above an always-technical guesser |
| 3 | `argument` F1 ≥ 0.55 |
| 4 | `reaction` F1 ≥ 0.60 |
| 5 | Predicted count per label within one post of the true count |

---

## Results

Not run yet. This section will hold the baseline vs. trained comparison, the
per-seed numbers, the confusion matrix, which criteria passed or failed, and
what broke.

---

## Repo layout

| Path | What it is |
|---|---|
| `fetch_hn.py` | Pulls the comment pool from the HN API (standard library only) |
| `label_definitions.txt` | One-line definitions, also fed to the zero-shot baseline |
| `labels.csv` | Hand labels |
| `criteria.md` | Acceptance targets and why |
| `takemeter.ipynb` | Fine-tunes DistilBERT, 70/15/15 stratified split, three seeds |
| `baseline.py` | Zero-shot baseline (`facebook/bart-large-mnli`) on the held-out split |
| `notes/distinctions.md` | Reading notes that led to the labels |

## Running it

Python 3.11 to 3.13.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python3 fetch_hn.py          # rebuild the pool (optional, results will differ)
jupyter notebook takemeter.ipynb
python baseline.py           # after the notebook writes test_split.csv
```

Everything runs locally on CPU. No API keys.

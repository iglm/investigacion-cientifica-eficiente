[Español](metodologia-auditorias.md) · **English**

# Audit methodology

Author: **Lucas Mateo Tabares Franco**

## Honest origin

The methodology existed and was solid, but it lived scattered across
per-domain procedures: agent-failure audits, repository relevance,
book covers, reference verification, delegated deliveries,
deployments and technical-claim scope. This document unifies it into
one reusable method with no domain bias: it works for books,
repositories, agents, servers, data, processes and documents.

Think of inspecting a farm lot by lot: first the full inventory, then
each lot with its evidence, and finally the verdict with what is
missing. Nobody declares a farm healthy by looking only at the gate.

## Non-negotiable principles

1. **Read-only first.** The audit diagnoses; repairing, publishing,
   deleting or redeploying is a separate task with its own approval.
2. **Full inventory before opinion.** Total and breakdown declared;
   each snapshot stands by its reading date and time.
3. **Nothing is audited from memory.** Open the real source: file,
   record, API, live service or current PDF, with a hash when it
   applies.
4. **Proven versus unproven.** Every cell distinguishes what was
   verified from what was assumed; "connected", "served" or "ready"
   do not prove delivery or verification.
5. **One verdict per item, with its datum.** Each row carries a label
   and a one-line why backed by evidence (date, size, hash, count,
   open PR, test run).
6. **Count reconciliation.** Verdicts must sum to the inventory total.
   If they do not match, fix the report; never average or round away
   the difference.
7. **Negatives verified twice.** "Does not exist" from a truncated or
   escaped search is not evidence of absence: re-verify normalized or
   request the full source. A truncated tree does not prove empty.
8. **The producer does not approve itself.** The verifier differs from
   the producer; a delegated delivery is opened and read (opening,
   middle and closing) before its score or green label is accepted.
9. **Closure evidence per finding.** Every plan item states what proof
   closes it. Without that proof it is promised, not done.
10. **Trial by fire.** Every system audit closes with a real
    end-to-end test, not partial readings: an active service is not a
    proven deployment; a small probe is not persistent automation.
11. **Sensitive items are not opened.** Items excluded by rule are
    counted in the total, marked untouchable, and their content is
    neither listed nor summarized. Zero secrets in the report.
12. **The owner's decision.** The report proposes prioritized
    verdicts; archiving, deleting, publishing or redeploying requires
    the owner's word per item.

## Eight-step flow

| Step | What happens | Verifiable product |
|---|---|---|
| 1. Scope | Question, universe to audit, exclusions and brakes in writing | Scope and objective stop |
| 2. Inventory | Full listing with metadata and reading date/time | Total and breakdown that match |
| 3. Evidence | Open each item at its source; hash/md5 when it applies | One row per item with evidence |
| 4. Verdicts | One label per item with its one-line why | Pass/fail table or verdicts |
| 5. Root cause | Layers: process, tool, incentive, documentation | Causes, not only symptoms |
| 6. Prioritized plan | P0 before continuing, P1 complete the chain, P2 harden | Plan with closure evidence per item |
| 7. Trial by fire | Real end-to-end test of the fix or the system | Observed result, not declared |
| 8. Delivery | First what the owner must decide, then the evidence | Report with reconciled counts |

## Reusable verdict labels

Adapt the vocabulary to the domain, keeping one label per item:
`strengthen`, `keep`, `untouchable`, `keep while a process is open`,
`review/archive`, `review/merge`, `already archived`; or in binary
form `pass` / `fail` with evidence per row, as in book-by-book cover
audits.

## Domain audits already proven

- **Agents and automation:** proven/unproven table per agent
  (connection, wake-up/claim, complete delivery), root-cause layers
  (lease/heartbeat, invisible verification, FIFO order, backup turned
  off before proving the replacement, prompt as operating system,
  scope-based security) and a trial by fire: a probe mission
  abandoned on purpose must re-announce itself.
- **Repositories:** API inventory, tree per repo excluding sensitive
  ones, exact and typographic duplicates, system core highlighted,
  verdict per repo and public/private/fork reconciliation. Read-only
  from start to finish.
- **Books and covers:** current PDF downloaded and md5 verified
  against the live record before looking at it; first and last pages
  viewed; pass/fail table per book; repair as a new version of the
  same DOI preserving original authorship and license.
- **References and citations:** title and authors from the front
  matter of the archived published version, DOI read from the source
  never from memory, cited values against the exact table/passage,
  retractions checked and gaps declared. See
  [verificacion-de-citas.en.md](verificacion-de-citas.en.md).
- **Delegated deliveries:** existence, topic match and padding
  rejection before scoring; at least one load-bearing figure or
  citation verified against its source.
- **Deployments:** prior backup, syntax checked, service status read
  after restart and a live test with the real caller before saying
  "deployed".
- **Technical claims:** named scope (product, feature, model/version
  and source) and anything unchecked marked `[por verificar]`,
  without extending the claim to the whole product.

## Closure and record

- The report is recorded with date, counts, hashes and paths; the
  mission closes by re-reading the record and citing its identifier.
- Anything repaired by hand is declared manual; human intervention is
  never sold as automation.
- If the audit finds documentation drift (counts that disagree, old
  rules living beside current ones), it enters the plan as a finding,
  not as a footnote.

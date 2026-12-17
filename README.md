# Mergify Merge Queue Test

Queue conflict scenario 1: evaluate Mergify's ordering and conflict handling.

The repository contains a small pricing module, tests, a two-version CI
matrix, and an optional slow check. It is intentionally easy to modify from
multiple branches while still producing meaningful queue behavior.

See [`EXPERIMENTS.md`](EXPERIMENTS.md) for a practical evaluation plan. The
repository does not contain Mergify credentials or production configuration;
those should be added only in the temporary GitHub test repository through
appropriate secrets and settings.

## Mergify Configuration

`.mergify.yml` defines a serial queue for pull requests targeting `main`. The
queue requires the two Python matrix checks and the slow integration check,
then merges one pull request at a time using squash merges. Queue labels and
status comments are enabled so the evaluation can compare Mergify's feedback
with the manual baseline. It also enables Mergify auto-queueing after the
required checks pass and defines a merge-protection gate for `main`.

The GitHub ruleset must separately require the `Mergify Merge Protections`
check. That is what blocks a normal merge when the gate is not satisfied; the
Mergify configuration alone does not change GitHub's merge button.

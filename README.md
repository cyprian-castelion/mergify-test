# Mergify Merge Queue Test

Small local fixture for evaluating Mergify's GitHub merge queue workflow and
overall developer experience.

The repository contains a small pricing module, tests, a two-version CI
matrix, and an optional slow check. It is intentionally easy to modify from
multiple branches while still producing meaningful queue behavior.

See [`EXPERIMENTS.md`](EXPERIMENTS.md) for a practical evaluation plan. The
repository does not contain Mergify credentials or production configuration;
those should be added only in the temporary GitHub test repository through
appropriate secrets and settings.

This change is used to verify pull-request CI workflow behavior.

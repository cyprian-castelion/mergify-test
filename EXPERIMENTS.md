# Merge Queue Experiments

The goal is to evaluate Mergify from a developer and maintainer perspective,
not to build a production application. Push this repository to a temporary
GitHub repository, enable branch protection on `main`, and require the `test`
job for pull requests.

## Baseline Setup

- Require pull requests before merging.
- Require the `test` checks for both Python versions.
- Disable direct pushes to `main` after the initial setup.
- Open several pull requests concurrently so queue behavior is visible.
- Record how the queue communicates status, rebases branches, and handles a
  failing item.

## Scenarios

1. **Independent changes**: Open three PRs that add separate tests or helper
   functions. Add them to the queue together and compare ordering with the
   order shown to authors.
2. **Shared-file changes**: Create two PRs that edit the same function in
   `merge_queue_demo/cart.py` in different ways. Observe whether the queue
   serializes, rebases, or reports a conflict clearly.
3. **Dependency chain**: Create PR B from PR A, then queue both. Test whether
   the dependency is understood and whether the UI explains the relationship.
4. **Failing item**: Queue a PR that changes the expected tax total so tests
   fail. Observe whether later entries remain queued and how recovery works
   after the PR is fixed.
5. **Slow check**: Use the `Slow CI Check` pull-request workflow as an optional
   required check in a separate branch-protection experiment. It runs the
   tests and waits 30 seconds. Compare feedback time and queue visibility for
   slow checks.
6. **Update while queued**: Push another commit to a queued PR and observe
   whether it is removed, rebuilt, or automatically revalidated.
7. **Draft and approval flow**: Queue a draft PR, then mark it ready and add an
   approval. Capture which state transitions are obvious to authors.

## UX Notes

For each scenario, record the number of clicks, status names, unexpected
states, notifications, time to feedback, and what an author or maintainer had
to infer without documentation. Keep notes in this file or in a separate
temporary document; do not add credentials or production configuration.

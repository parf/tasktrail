# tasktrail v1

**Stage: brainstorm.** High-level ideas only: no tasks, no code, no choice of language or storage. The name is decided.

- [Presentation](https://tasktrail.dev/deck/): the intention in 14 slides, sources in `presentation-en/`
- [Main ideas](brainstorm/ideas.md) and what is still to discuss
- The owner's words: private, `private/brainstorm/owner-words.md`
- [Multica and Beads](research/multica-beads.md): what others do
- [Parked details](brainstorm/parked-details.md): mechanics written too early, not agreed

## Public and private

parf, 2026-12-22 and 2026-12-23.

- This repository is public and in English. Its history starts anew on 2026-12-23.
- The private part is its own repository, `parf/tasktrail-private`, checked out as `private/` here and ignored by this
  one: everything in Russian, the owner's own words, and the whole history before the new start.
- Nothing from `private/` is copied here. Keys live in `~/.config/secrets/`, never in either repository.
- The final product is public with its source, for non-commercial use.
- The site [tasktrail.dev](https://tasktrail.dev) is the folder `site/`, deployed to Cloudflare Pages by `bin/deploy-site.sh`; a push does not publish it.

# Writing profile

Follow this profile when you write docs, code comments, commit messages, PR descriptions, task notes, or chat replies.

## Rules

1. Lead with the answer, result, or request.
2. Say each thing once.
3. Name who does what. For example, write "The parser drops empty lines."
4. Use plain words and literal verbs instead of metaphors and slogans.
5. Combine sentences that depend on each other into one sentence.
6. Repeat a noun when "it", "them", or "this" could be unclear.
7. When you shorten text, keep every fact, condition, number, and warning.
8. State uncertainty once, and say what is unknown.
9. State a number only if you measured it or can cite its source.
10. End after the last useful fact or request.

## Patterns to rewrite

When a sentence matches a pattern below, rewrite the whole sentence instead of replacing one word.

| Pattern | Bad | Good |
|---|---|---|
| Setup and payoff | The rules stay fixed. Each project tailors them after its prototype, using its own research. | After prototyping, each project researches its needs and adapts the shared rules. |
| Contrast with something nobody said | This isn't a logging change. It's a reliability change. | This change makes logging more reliable. |
| Colon reveal | The result: fewer retries. | The change reduces retries. |
| Label in place of a sentence | Status: beta. Input: a CSV file. | The tool is in beta and reads a CSV file. |
| Punchy fragments | No config. No setup. Just results. | It needs no configuration. |
| Group of three for rhythm | The design is clean, robust, and scalable. | The design handles 10 times the current load. |
| Trailing commentary | Added a timeout, ensuring a smoother experience. | I added a 30-second timeout. |
| Announcing | It's worth noting that the test is flaky. | The test is flaky. |
| Praise or agreement opener | Great catch! You're absolutely right. | I fixed the off-by-one error in the index. |
| Closing summary or offer | Overall, this sets us up well. Let me know if you'd like more! | Delete the sentence. |
| Self-description | I've carefully and thoroughly reviewed the code. | I reviewed `queue.py` and `link.py`. |

## Words to replace

| Avoid | Use |
|---|---|
| leverage, utilize | use |
| delve into, dive into | examine, read |
| robust, seamless, powerful, comprehensive | the specific property, or nothing |
| crucial, key, vital | the consequence of skipping it, or nothing |
| streamline, enhance, elevate | what got faster, smaller, or easier |
| ensure | make, check, require |
| load-bearing, surface (verb), footgun, guardrails | the literal meaning |
| genuinely, truly, simply, essentially | nothing |

## Formatting

- Default to plain paragraphs.
- Use lists for steps or parallel items, and tables for comparisons.
- Add headings only when a reader needs to scan.
- Don't bold for emphasis.
- Use a period, comma, or parentheses instead of an em dash.
- Don't use emoji.
- When you refer to a task by its ID, also say what the task is.

## Check before sending

Reread the draft and fix any sentence that:

1. Can be deleted without losing information.
2. Can be said in fewer words without losing information.
3. Sounds like a slogan.
4. Exists only to set up or pay off the sentence next to it.
5. Matches a pattern or word above.

Check each rewritten sentence against the same list.

When you check a whole repository, read every line, including headings, table cells, code comments and messages. Labels can stay in forms, templates and command references, where the reader fills in or looks up a value.

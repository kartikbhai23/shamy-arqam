# Contributing

Thanks for looking. Small, focused pull requests are the easiest to review and merge.

## Setting up

```
git clone https://github.com/omarelshamy25x/shamy-arqam.git
cd shamy-arqam
python -m pip install -e .[test]
pytest -q
```

Python 3.8 and up. No new runtime dependencies: the standard library is the whole toolkit,
and that is a feature.

## What makes a good change

1. **One thing per pull request.** A word table fix, a separator case, a CLI flag.
2. **A test that would fail without your change.** Say in the pull request how you checked
   that: remove the change, watch the test fail.
3. **A stated source for any Arabic spelling you add.** A dictionary entry, a style guide, or
   a clear explanation of how it is said. Guessed spellings are worse than missing ones.
4. **Honesty about what you did not run.** If you did not run the full suite, say so.

## Good first issues

Issues labelled `good first issue` are scoped to one file and one test. Comment "I'll take
this" and open a pull request when it works; nothing has to be assigned first.

## What will not be merged

- Copied code or copied text from another project, whatever its licence. Write it yourself.
- A new dependency for something the standard library already does.
- Changes that make the words table mix registers: Egyptian and Modern Standard Arabic are
  separate tables, not one blended one.

## After you open a pull request

It gets reviewed the same day. The owner merges working pull requests with a merge commit, so
your commit stays under your name.

Prepared with AI assistance.

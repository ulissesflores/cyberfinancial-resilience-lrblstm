## What changes, and why

<!-- Two or three lines. Link the issue if there is one. -->

## Checks

- [ ] `python -m pytest -q`
- [ ] `ruff format --check scripts && ruff check scripts`
- [ ] `interrogate -vv -f 100 scripts`
- [ ] `python -m compileall scripts`
- [ ] I did not edit a frozen file (`runs/<RUN_ID>/`, `the published release v0.1.1`), or this is a new version
- [ ] A number, a claim or a behaviour changed: the test that locks it changed too
- [ ] No secret, token, personal path or e-mail address in the diff

By contributing you agree that your contribution is licensed under the terms in `NOTICE`.

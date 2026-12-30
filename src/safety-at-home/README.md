# Beta-test page (AI safety@home)

The source of averroeslabs.org/safety-at-home/, where beta testers start the harness. `body.html` is the page's content; `build.py` puts it in the site's frame and writes the beta copy of the harness next to it:

```bash
python3 src/safety-at-home/build.py
```

The prompt on the page has the agent download `safety-at-home/start.md` with curl: the beta copy of `harness/start.md`, with three changes: a note that it is a beta test, a `-beta` version suffix, and `SHARE_WITH=JasonFantl` in its `harness/defaults.env`, so each run gives that account read access to its private repo. Each version is also kept at `safety-at-home/<version>/start.md`, so the SHA-256 a run records always matches a file online. Our own runs use `harness/start.md` as it is, with no sharing. The page's name and path are `NAME` and `PATH` in `build.py`.

It reads the harness (`harness/start.md`) and the example papers from the private research repo, `research/spare-compute-for-ai-safety-private`, and the nav bar from `research/averroes-guidelines/publish-kit/site_nav.py`. To bring testers' shared runs into that repo's `test-runs/`, run its `test-runs/collect-beta.sh` signed in to gh as that account, then rebuild the dashboard.

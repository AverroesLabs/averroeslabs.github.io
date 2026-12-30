#!/usr/bin/env python3
"""Builds the website's beta-test page and the files the beta prompt points to, from harness/start.md and body.html.

Usage: python3 src/safety-at-home/build.py   (from the website repo)

Reads the harness and the example papers from the private research repo,
research/spare-compute-for-ai-safety-private beside this website checkout, and the shared nav bar from
research/averroes-guidelines/publish-kit/site_nav.py.

Writes, in <website>/safety-at-home/:
- index.html: body.html inside the site's frame (head, fonts and header from <website>/letters/index.html);
- start.md: the beta copy of the harness, which the prompt points to. It differs from harness/start.md in three
  places: a "-beta" version suffix, a note that it is a beta test, and SHARE_WITH in harness/defaults.env, so each
  run shares its private repo, read-only, with that account;
- <version>/start.md: the same file, kept for every version, so each run's recorded SHA-256 matches a file online.
Also refreshes the nav bar on the site's main pages with site_nav.py; the menu's entries are set there, in ITEMS.
"""
import io, os, re, subprocess, sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(HERE, "..", ".."))                       # the website repo
RESEARCH = os.path.abspath(os.path.join(SITE, "..", "..", "research"))       # beside the website folder
sys.path.insert(0, os.path.join(RESEARCH, "averroes-guidelines", "publish-kit"))
import site_nav  # noqa: E402  the site's nav bar, shared by every page

NAME = "AI safety@home"  # the project's name on the site; the menu shows it with "(beta)"
SHARE_WITH = "JasonFantl"
PRIVATE = os.path.join(RESEARCH, "spare-compute-for-ai-safety-private")
HARNESS = os.path.join(PRIVATE, "harness", "start.md")
PATH = "safety-at-home"  # the page is averroeslabs.org/<PATH>/
URL = "https://averroeslabs.org/%s/" % PATH
NOTE = ("**Beta test.** This copy of the harness is for beta testing. Each run gives Averroes Labs read access to "
        "its private repo, so we can check that the harness works and fix what goes wrong. Nothing is published from "
        "the run: its papers stay in the contributor's private repo and will be published later on a dedicated platform.")
MENU_PAGES = ["index.html", "blog/index.html", "letters/index.html"]
# Example papers shown in the page's dropdown: (run, path in the run's repo, title, page shown as the thumbnail:
# 1 for the title page, or the page with the key figure, alternated so the cards do not all look alike). Copied from the runs' pushed
# branches into <website>/safety-at-home/examples/ as <run>-<file>. Chosen for impact rating and spread of topics.
EXAMPLES = [
    ("wiaas6j0", "publications/0004-clean-sheet-warning.pdf", "Failing a task in every try does not mean that the next model will fail it too", 2),
    ("wiaas6j0", "publications/0010-one-word-about-secrecy.pdf", "One word about secrecy can set off a sabotage monitor", 1),
    ("sfizem2k", "publications/0001-pressure-free-calibration.pdf", "Deception probes calibrated on test runs misstate their false-alarm rate once a sentence on the task's topic is added to the prompt", 2),
    ("lb4xxvwn", "publications/0001-where-a-monitor-reads.pdf", "Harmless text after a jailbroken request hides it from a probe that reads the end of the user's text", 1),
    ("3bgszvaw", "publications/0001-turned-scale.pdf", "After bad financial advice, models rate themselves as misaligned, but often only when misaligned is at the top of the scale: a replication", 2),
]
RUNS = os.path.join(PRIVATE, "test-runs")


def once(old, new, s):
    assert s.count(old) == 1, "expected exactly one: " + old[:60]
    return s.replace(old, new)


def main():
    site = SITE
    out = os.path.join(site, PATH)
    t = open(HARNESS).read()
    version = re.search(r"^Harness version (\S+?)\.\s", t, re.M).group(1)
    beta = version + "-beta"
    t = once("Harness version %s." % version, "Harness version %s." % beta, t)
    t = once("~~~~ file=harness/VERSION\n%s\n~~~~" % version, "~~~~ file=harness/VERSION\n%s\n~~~~" % beta, t)
    t = once("\nSHARE_WITH=\n", "\nSHARE_WITH=%s\n" % SHARE_WITH, t)
    first = t.index("\n\n") + 2  # after the title
    t = t[:first] + NOTE + "\n\n" + t[first:]
    assert version not in t.replace(beta, ""), "version string left unsuffixed somewhere"
    write(site, os.path.join(out, beta, "start.md"), t)
    write(site, os.path.join(out, "start.md"), t)
    for run, path, _, shown in EXAMPLES:
        pdf = subprocess.run(["git", "-C", os.path.join(RUNS, "Spare-compute-for-AI-safety-project-" + run), "show", "origin/HEAD:" + path],
                             capture_output=True, check=True).stdout
        dest = os.path.join(out, "examples", "%s-%s" % (run, os.path.basename(path)))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if not os.path.exists(dest) or open(dest, "rb").read() != pdf:
            open(dest, "wb").write(pdf)
            print("wrote", os.path.relpath(dest, site))
        thumb = dest[:-4] + ".webp"  # the chosen page, 480 px wide, shown at half that on the page
        png = subprocess.run(["pdftoppm", "-png", "-f", str(shown), "-l", str(shown), "-scale-to", "480", dest],
                             capture_output=True, check=True).stdout
        buf = io.BytesIO()
        Image.open(io.BytesIO(png)).convert("RGB").save(buf, "WEBP", quality=80)
        if not os.path.exists(thumb) or open(thumb, "rb").read() != buf.getvalue():
            open(thumb, "wb").write(buf.getvalue())
            print("wrote", os.path.relpath(thumb, site))
    write(site, os.path.join(out, "index.html"), page(site, beta))
    for p in MENU_PAGES:
        path = os.path.join(site, p)
        write(site, path, site_nav.update(open(path).read(), site_nav.current_of(p)))


def write(site, path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path) or open(path).read() != text:
        open(path, "w").write(text)
        print("wrote", os.path.relpath(path, site))


def examples():
    cards = ""
    for run, path, title, _ in EXAMPLES:
        f = "examples/%s-%s" % (run, os.path.basename(path))
        cards += ('<a class="paper" href="%s"><img src="%s" alt="" width="240" height="311" loading="lazy"><span>%s</span></a>'
                  % (f, f[:-4] + ".webp", title.replace("'", "&rsquo;")))
    return ('<details class="examples"><summary>Example papers from our test runs</summary>'
            '<div class="papers">%s</div></details>' % cards)


def page(site, beta):
    frame = open(os.path.join(site, "letters", "index.html")).read()
    head = frame[:frame.index("</style>") + len("</style>")]
    title = "%s (beta) · Averroes Labs" % NAME
    desc = "Use your AI subscription to run autonomous agents that do AI safety research and write papers on their own. Beta test."
    for a, b in [("<title>Letters · Averroes Labs</title>", "<title>%s</title>" % title),
                 (re.search(r'<meta name="description" content="[^"]*">', head).group(0), '<meta name="description" content="%s">' % desc),
                 ('<meta property="og:title" content="Letters · Averroes Labs">', '<meta property="og:title" content="%s">' % title)]:
        head = once(a, b, head)
    head = head.replace("https://averroeslabs.org/letters/", URL)  # canonical and og:url
    header = frame[frame.index("<body>"):frame.index("<main>")]
    header = header.replace('<a href="/letters/" aria-current="page">Letters</a>', '<a href="/letters/">Letters</a>')
    header = site_nav.update(header, "safety")
    body = open(os.path.join(HERE, "body.html")).read().replace("{NAME}", NAME).replace("{HARNESS}", "/%s/start.md" % PATH).replace("{URL}", URL).replace("{EXAMPLES}", examples())
    footer = ('\n    <footer>\n      <div class="inner">\n        <span>Beta, harness %s</span>\n        <span>averroeslabs.org</span>\n'
              '      </div>\n    </footer>\n  </div>\n</body>\n</html>\n' % beta)
    return head + "\n</head>\n" + header + body + footer


if __name__ == "__main__":
    main()

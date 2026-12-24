# Notes for working on this repository

- The website of Togetherings, the organization: two pages by hand, no build step. README.md says how it works.
- The only scripts are the theme chooser's (`site/theme.js`) and December's snow (`site/snow.js`), and the pages work without
  them. Dark colours stay in the stylesheet's one dark `@media` rule, which the theme chooser turns on or off. The website of
  Faya Games (togetherings-org.github.io) has the same `site/snow.js`: change both together.
- `site/index.html` and `site/fr/index.html` keep the same parts and links in the same order (a test checks): change both.
  English and French only, unless the owner says so.
- Words people see: plain words, sentence case, active voice, and the Oxford comma in English lists (not in French). We're
  "we". Say "Peace Corps" in French too (the owner's choice).
- Faya Games and Faya Spot are separate projects of Togetherings. Don't link to `faya.spot`: on the internet, it only tells
  people how to get back to their own box. Link to its part of the Use offline page on faya.games.
- The blog is Ryan's own, at `salone.togetherings.net`: keep it small, and clearly personal.
- The colours and logos come from togetherings-org.github.io (`site/site.css` and `site/brand/`): change them there first.
- Changes reach `main` through pull requests whose **Checks passed** job is green; the owner merges.

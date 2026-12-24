# <img src="site/images/togetherings.svg" alt="" width="32" height="32"> Togetherings

The website of **Togetherings**, at **https://togetherings.org/** (and `/fr/` in French). It says what we do, and leads to our
projects: [Faya Games](https://faya.games/) and [Faya Spot](https://github.com/togetherings-org/faya-spot).

## How it works
Two pages, in English (`site/index.html`) and French (`site/fr/index.html`), that share `site/style.css`,
`site/theme.js` (the theme chooser: auto, light, or dark), and `site/snow.js` (falling snow in December, with a box beside the
theme chooser to turn it off; it starts off for anyone whose device asks for less motion). There's nothing to build: change the
files, and run `python3 -m http.server -d site` to see them in a browser. Keep the same parts and links in both languages, in the same order (a test checks).

[`pages.yml`](.github/workflows/pages.yml) publishes `site/` on GitHub Pages when it changes on `main`.

## Its address
- **In Settings > Pages:** the source is GitHub Actions, the custom domain is `togetherings.org`, and "Enforce HTTPS" is on.
- **`togetherings.org` (GoDaddy):** GitHub's four A records on the root, and a `www` CNAME to `togetherings-org.github.io`.
  Keep the `faya` record: the old address of Faya Games uses it.
- **`togetherings.net` (GoDaddy)** forwards here. Ryan's blog is at `salone.togetherings.net`, and `salone.togetherings.org`
  forwards to it.

## Working on it
Changes reach `main` through pull requests. Run the tests with `python3 -m unittest discover -s tests`.

## License
The code and words are under the [MIT license](LICENSE). The Togetherings, Faya Games, and Faya Spot logos (in `site/images/`,
and the people around a fire drawn in the pages) aren't: you can use them to link to our projects or write about them, but not
as the logo of something else.

---

The website of [Togetherings](https://github.com/togetherings-org).

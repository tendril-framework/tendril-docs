# Tendril documentation

The Sphinx parent portal for `docs.tendril.link`. It builds from this repository
alone. Each distribution keeps its own docs, releases and build environment.

## Local preview

Use Python 3.12 in a virtual environment from the repository root.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r docs/requirements.txt
python -m sphinx -W -b html docs _build/html
python -m http.server 8000 --bind 127.0.0.1 --directory _build/html
```

Visit <http://127.0.0.1:8000/>. Local search covers this build only.
The theme and original artwork come from tendril-sphinx. To preview a newer
compatible release, upgrade the theme in this environment and rebuild.

## Maintain the public catalogue

Edit [docs/catalogue.toml](docs/catalogue.toml) to add or update a listing.
The table name is the repository name under tendril-framework. Each entry
has a category and a one-line plain-text summary. The first occurrence of a
category sets its position. Entries within each category follow file order.

- Set `pypi = true` only for a published distribution with the same name.
- Use `docs` for the verified HTTPS documentation root, including the final
  slash. Optional `guide` and `api` paths are relative to that root.
  Use `legacy_docs` instead for an older standalone site.
- Keep versions on PyPI. Keep internal notes and infrastructure fixtures
  out of this public registry. Adding a subproject does not add a listing.

The Sphinx extension in `docs/_ext/` generates sections in memory and checks
the registry during the normal build. No separate generator or network lookup
is needed. Keep the marker in `docs/packages.rst`. Verify the rendered links
before pushing. Run `python -m unittest discover -s tests` to test the registry.

## First publication

1. Publish the contents of this directory as the repository root, including
   .readthedocs.yaml. Import the repository on Read the Docs and build latest.
2. Check the hosted project URL. In project settings add docs.tendril.link
   under Domains. Set the DNS CNAME for docs to the target shown by the service.
   Check for an existing record first. With Cloudflare use DNS only.
3. After DNS and certificate verification, set the custom domain as canonical.
   Verify HTTPS, navigation, favicon, search and the root redirect.
4. Add a public package site through the parent project's Subprojects settings.
   Confirm the chosen alias before linking /projects/ALIAS/en/latest/ from
   docs/catalogue.toml. Attaching a subproject redirects its original project domain.
   Test the previous URL and search from the parent for a unique child term.
   Keep a link back to the parent portal in each child. Search from a child
   does not automatically cover its siblings.

See [custom domains](https://docs.readthedocs.com/platform/stable/guides/custom-domains.html)
and [subprojects](https://docs.readthedocs.com/platform/stable/subprojects.html).

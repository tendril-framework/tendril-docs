Package development
===================

These conventions apply to new Tendril distributions. For existing packages,
check the repository's declared Python support and local test instructions first.

Define the contract
-------------------

Describe a minimal operation that another developer can use with only the
declared dependencies. State what callers must supply, what they receive,
which exceptions to handle and what state changes. Document import-time
effects and resource ownership where relevant.

For example, a configuration reader might distinguish a missing setting from
an invalid value. Test both behaviours. Let the consuming application decide
whether to use a default or stop.

Build a distribution
--------------------

* Target Python 3.12 or later. Use a ``src/`` layout and :doc:`shared namespaces <namespaces>`.
* Declare runtime requirements and optional features in ``pyproject.toml``.
  Keep development tools in dependency groups. Specify established minimum
  versions and bound known incompatibilities.
* Write inline annotations for public and internal functions. Use Ruff for
  annotation coverage and ty for static analysis. Keep the module layout
  independent of typing tools.
* Use Hatchling with hatch-vcs and release tags such as ``v1.2.3``. Build from
  a checkout with Git history and tags available.

Check the installed package
---------------------------

Run the repository's tox suite. Then build both distributions from a clean
checkout with the build frontend installed.

.. code-block:: bash

   python -m build

Install the wheel into a clean environment. From outside the checkout, test a
public operation and a representative failure. Repeat with a second distribution
that contributes to the same namespace. Uninstall one and verify the remaining
distribution still imports and behaves correctly.

Document the result
-------------------

Keep the reference material beside the package source. Include a standalone
example, integration notes where relevant and a public API reference. Explain
which distribution supplies each example import.

After verifying the published distribution
and its documentation, update the :doc:`catalogue <packages>` in
``tendril-docs``. Add the repository name, category, summary and public links
to ``docs/catalogue.toml``. The portal generates the listing at build time.

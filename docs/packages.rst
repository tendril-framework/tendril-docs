Package catalogue
=================

This catalogue grows as packages are documented. Each distribution has its own
dependencies, Python requirements and release history.

tendril-utils-core
------------------

Core utilities for Tendril.

* `Package and release history on PyPI <https://pypi.org/project/tendril-utils-core/>`_
* `Source on GitHub <https://github.com/tendril-framework/tendril-utils-core>`_

Install the distribution in an active virtual environment and check the installed version.

.. code-block:: bash

   python -m pip install tendril-utils-core
   python -c "from importlib.metadata import version; print(version('tendril-utils-core'))"

The distribution name is the argument to :func:`!importlib.metadata.version`.
For Python import paths, see :doc:`namespaces`.

Development tools
-----------------

`tendril-sphinx <https://pypi.org/project/tendril-sphinx/>`_ supplies the theme
for this portal. In a package documentation environment, install
``tendril-sphinx`` and set ``html_theme = "tendril"`` in ``conf.py``.
The sidebar follows the local Sphinx table of contents.
See the `theme source and examples <https://github.com/tendril-framework/tendril-sphinx/tree/v0.1.0/docs>`_.

`cookiecutter-tendril-package <https://github.com/tendril-framework/cookiecutter-tendril-package>`_
contains the original package template. Its legacy packaging and CI settings
predate the :doc:`current guidelines for new distributions <development>`.

Package catalogue
=================

Choose a package for your application or a tool for developing Tendril packages.
Follow the PyPI links for supported Python versions and release history.

.. contents:: On this page
   :local:
   :depth: 1

.. tendril-catalogue

Install a distribution
----------------------

For example, install the YAML utilities in an active virtual environment
and check which version is installed.

.. code-block:: bash

   python -m pip install tendril-utils-yaml
   python -c "from importlib.metadata import version; print(version('tendril-utils-yaml'))"

The distribution name is the argument to :func:`!importlib.metadata.version`.
For Python import paths, see :doc:`namespaces`. To create a distribution,
see :doc:`development`.

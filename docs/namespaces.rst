Shared namespaces
=================

A distribution name alone cannot tell you which Python modules it provides.
For example, a hypothetical distribution named ``tendril-example`` might install
both of these files.

.. code-block:: text

   tendril/config/example.py
   tendril/api/routers/example.py

A caller imports them independently.

.. code-block:: python

   import tendril.config.example
   import tendril.api.routers.example

A second distribution could install ``tendril/config/other.py`` without owning
either of the first two files. Both distributions contribute to ``tendril.config``.

Find the provider of an installed file
--------------------------------------

Use the file records of the installed distributions to look up a specific path.
Replace the example path with the module you are investigating.

.. code-block:: python

   from importlib.metadata import distributions

   target = "tendril/config/example.py"
   for dist in distributions():
       if any(path.as_posix() == target for path in dist.files or ()):
           print(dist.metadata["Name"], dist.version)

For a regular package, look for its ``__init__.py``. Multiple matches deserve
investigation because uninstalling one distribution may remove a shared file.
Editable installs may record a path hook instead of the source files, so no
match is inconclusive. Check the relevant source checkout in that case.

Adding a contribution
---------------------

New distributions use `PEP 420 <https://peps.python.org/pep-0420/>`_ implicit
namespaces. Leave shared directories free of ``__init__.py``. Regular packages
owned by one distribution can still use that file.

Older distributions may extend a namespace with ``pkgutil.extend_path``.
Test direct imports and discovery separately during migration. Recursive
``pkgutil.walk_packages`` scans can miss implicit directories even when direct
imports succeed. See :doc:`development` for integration checks.

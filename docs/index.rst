Tendril Framework
=================

Tendril is a collection of Python packages for managing engineering information.
Install the distributions you need and use their capabilities through a shared
Python namespace.

.. toctree::
   :hidden:

   packages
   namespaces
   development

.. container:: paths

   :doc:`packages`
      Find a distribution, its source repository and installation instructions.

   :doc:`namespaces`
      Trace a Python import back to the distribution that supplies it.

   :doc:`development`
      Define a package boundary, document the public API and test the installed wheel.

.. rubric:: First principles

A distribution is the unit you install and release. A module is the unit you
import. One distribution may contribute modules in several places, and several
distributions can share a namespace. Start with the :doc:`namespace guide <namespaces>`
if you are working with an unfamiliar import.

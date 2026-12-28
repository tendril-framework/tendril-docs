"""Public Tendril documentation. Builds without any framework checkout."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "_ext"))
extensions = ["tendril_catalogue"]

project = "Tendril"
author = "Chintalagiri Shashank"
copyright = "2026, Chintalagiri Shashank"
language = "en"
html_title = "Tendril documentation"
html_theme = "tendril"
html_theme_options = {"is_portal": True}
html_use_index = False
html_copy_source = False
html_show_sourcelink = False
exclude_patterns = ["_build"]

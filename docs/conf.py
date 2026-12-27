"""Sphinx configuration for the pydharma documentation."""

project = "pydharma"
author = "YOUR_NAME"
copyright = "2026, YOUR_NAME"

extensions = [
    "myst_nb",
    "sphinx_copybutton",
]

# "alert" and the math fence let the same sources render on GitHub and in Sphinx.
myst_enable_extensions = [
    "alert",
    "colon_fence",
    "deflist",
    "dollarmath",
]
myst_fence_as_directive = ["math"]
myst_heading_anchors = 3

nb_execution_mode = "off"

exclude_patterns = ["_build", "jupyter_execute", "Thumbs.db", ".DS_Store"]

html_theme = "pydata_sphinx_theme"
html_title = "pydharma"
html_theme_options = {
    "github_url": "https://github.com/MatheusEstatistico/pydharma",
    "navigation_with_keys": False,
}

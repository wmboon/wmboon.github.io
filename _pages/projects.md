---
permalink: /projects/
title: "Projects"
---

### [PyGeoN](/pygeon/)
A Python package for Geo-Numerics: our open-source software on [GitHub](https://github.com/compgeo-mox/pygeon).


### [MiDiROM](/midirom/)
Deep learning enhanced numerical simulations of mixed-dimensional models for subsurface flow.

# Research themes

{% comment %}
  Generated from the pages in _pages with "theme: true", sorted by the number of papers
  with the page's tag (most first), then alphabetically. The link text is "theme_title".
{% endcomment %}
{%- assign themes = "" | split: "" -%}
{%- assign theme_pages = site.pages | where: "theme", true -%}
{%- for tp in theme_pages -%}
  {%- assign n = site.tags[tp.taxonomy].size | default: 0 -%}
  {%- assign key = 1000 | minus: n | append: "|" | append: tp.theme_title | append: "|" | append: tp.url -%}
  {%- assign themes = themes | push: key -%}
{%- endfor -%}
{%- assign themes = themes | sort -%}
{% for key in themes %}
{%- assign parts = key | split: "|" %}
### [{{ parts[1] }}]({{ parts[2] | relative_url }})
{% endfor %}

<!-- 

### Benchmarks for flow in fractured porous media -->
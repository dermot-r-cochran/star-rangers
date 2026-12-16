---
layout: base.njk
title: "Episode 4"
eleventyComputed:
  description: "Chapters in Season 20, Episode 4 of {{ site.name }}."
permalink: /seasons/s20/e04/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s20/">Season 20</a></li>
    <li aria-current="page">Episode 4</li>
  </ol>
</nav>

<h1 class="page-title">Season 20 · Episode 4</h1>
<p class="page-intro">
  A custom. On mending day the machines of the shelf are walked in to Chipping Aldbury, each by somebody of its house, and the clerk calls them by name. Every one of them was carried. One name is not answered, and when the mending store is opened its list says three of a part and its shelf holds two. The constable has not far to send it: the Detective is in the yard, with her own house's machine.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins with a list in which every number has only ever been made smaller, and ends with something written at the foot of it.
</p>

{% set seasonNumber = "20" %}
{% set episodeNumber = "4" %}
{% set hasEpisodeChapters = false %}
<ul class="chapter-list" role="list">
{% for chapter in collections.chapters %}
  {%- if (chapter.data.season ~ "") == seasonNumber and (chapter.data.episode ~ "") == episodeNumber -%}
    {%- if not hasEpisodeChapters %}{% set hasEpisodeChapters = true %}{% endif -%}
    <li class="chapter-list__item">
      <a href="/star-rangers{{ chapter.url }}">
        <span class="chapter-list__code">{{ chapter.data.id | upper }}</span>
        <span class="chapter-list__title">{{ chapter.data.title }}</span>{%- set mins = chapter | readingMinutes -%}{% if mins %}<span class="chapter-list__time">about {{ mins }} min</span>{% endif %}
        {%- if chapter.data.location -%}
        <span class="chapter-list__loc">{{ chapter.data.location }}</span>
        {%- endif -%}
        {%- if chapter.data.description -%}
        <span class="chapter-list__desc">{{ chapter.data.description }}</span>
        {%- endif -%}
      </a>
    </li>
  {%- endif -%}
{% endfor %}
</ul>
{% if not hasEpisodeChapters %}
  <p class="page-intro">This edition carries no chapters of this episode.</p>
{% endif %}

{% include "episode-nav.njk" %}

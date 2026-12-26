---
layout: base.njk
title: "Episode 5"
eleventyComputed:
  description: "Chapters in Season 24, Episode 5 of {{ site.name }}."
permalink: /seasons/s24/e05/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s24/">Season 24</a></li>
    <li aria-current="page">Episode 5</li>
  </ol>
</nav>

<h1 class="page-title">Season 24 · Episode 5</h1>
<p class="page-intro">
  The early summer, in <a href="/star-rangers/lore/venice/">Venice</a>. A window lies on Flavia Zennaro's bench with one corner standing clear of it, and beside it her learner's ruled book is open at one line. The window is for a frame at the Furlans', where the coffee is made for the second carry.
</p>
<p class="page-intro">
  One chapter, and a whole short story. It begins with a line in a book, and ends at the bench that evening with two words on a slate.
</p>

{% set seasonNumber = "24" %}
{% set episodeNumber = "5" %}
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
  {% set emptyKind = "episode" %}{% include "season-empty.njk" %}
{% endif %}

{% include "episode-nav.njk" %}

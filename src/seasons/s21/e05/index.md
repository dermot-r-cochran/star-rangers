---
layout: base.njk
title: "Episode 5"
eleventyComputed:
  description: "Chapters in Season 21, Episode 5 of {{ site.name }}."
permalink: /seasons/s21/e05/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s21/">Season 21</a></li>
    <li aria-current="page">Episode 5</li>
  </ol>
</nav>

<h1 class="page-title">Season 21 · Episode 5</h1>
<p class="page-intro">
  A count. On the fortieth morning the navigator has three figures and the camp log wants one of them. At the javelin's cradle she works the other two into a rate, lays her own log beside the camp's, and finds where half the days went.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins with a figure nobody asked for, and ends a day later with a count given from the post's mark for the tenth time.
</p>

{% set seasonNumber = "21" %}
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

---
layout: base.njk
title: "Episode 6"
eleventyComputed:
  description: "Chapters in Season 21, Episode 6 of {{ site.name }}."
permalink: /seasons/s21/e06/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s21/">Season 21</a></li>
    <li aria-current="page">Episode 6</li>
  </ol>
</nav>

<h1 class="page-title">Season 21 · Episode 6</h1>
<p class="page-intro">
  Weather. On the fifty-first morning a squall crosses the stand while a call is running, and the crowns move with nobody behind them. Everyone of the stand in sight takes hold. Nobody is hurt, and none of it is the party's doing. From what is called across the rock afterwards, the linguist files a marking that the desk has had on its sheets since the first night, at the lowest band he has.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins with a wind that nobody sent, and ends four mornings later with an order of the first day withdrawn and one sentence built.
</p>

{% set seasonNumber = "21" %}
{% set episodeNumber = "6" %}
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

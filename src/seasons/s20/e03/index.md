---
layout: base.njk
title: "Episode 3"
eleventyComputed:
  description: "Chapters in Season 20, Episode 3 of {{ site.name }}."
permalink: /seasons/s20/e03/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s20/">Season 20</a></li>
    <li aria-current="page">Episode 3</li>
  </ol>
</nav>

<h1 class="page-title">Season 20 · Episode 3</h1>
<p class="page-intro">
  A watcher. At dusk a quarry hand trims and fills a lamp in the shelter on the wold above Coldharbour, which nobody keeps. Over the hill at Sheercombe the quarry's oil store has counted short for two winters, and the woman who signs the tally will not sign it wrong a second time. The constable sends it up, and the Detective of the shelf goes after four jars of oil.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins with a lamp filled to the neck and ends with the same lamp filled a little over half.
</p>

{% set seasonNumber = "20" %}
{% set episodeNumber = "3" %}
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

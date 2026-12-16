---
layout: base.njk
title: "Episode 5"
eleventyComputed:
  description: "Chapters in Season 20, Episode 5 of {{ site.name }}."
permalink: /seasons/s20/e05/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s20/">Season 20</a></li>
    <li aria-current="page">Episode 5</li>
  </ol>
</nav>

<h1 class="page-title">Season 20 · Episode 5</h1>
<p class="page-intro">
  The strange thing itself. After dark at Aldbury Parva, at the end of a shearing supper, a child points over the wold wall at the long pale light that the shelf calls home, and asks the oldest woman in the village which part of it she came from. Two parishes share a common that is divided at a stone, and the stone cannot be found. She saw it set, when she was about four, and the Detective is coming in the morning to ask her where.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins with a question that nobody had thought to ask her, and ends with an entry in the Return Book that looks like no other.
</p>

{% set seasonNumber = "20" %}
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
  <p class="page-intro">This edition carries no chapters of this episode.</p>
{% endif %}

{% include "episode-nav.njk" %}

---
layout: base.njk
title: "Episode 1"
eleventyComputed:
  description: "Chapters in Season 18, Episode 1 of {{ site.name }}."
permalink: /seasons/s18/e01/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s18/">Season 18</a></li>
    <li aria-current="page">Episode 1</li>
  </ol>
</nav>

<h1 class="page-title">Season 18 · Episode 1</h1>
<p class="page-intro">
  A custom. Every morning at Teach na Faire the keeper of the vigil reads the line the night's sitter wrote, initials it, and carries the book across the yard to whoever has the day's first work. <a href="/star-rangers/characters/maire-aireach/">Máire Aireach</a> has done it for forty years, beside her trade, which is glass. On the morning after midsummer eve the line says what most of them say.
</p>
<p class="page-intro">
  Before noon <a href="/star-rangers/characters/orsava/">Orsava</a>, a boundary analyst of the Survey Corps, walks up the lane from the mast. The Survey has opened a closing count on the place the house watches, and she has come to say so in person and to ask for a chair. One chapter, and a whole short story: it begins with a book handed to the day and ends in the vigil room on the shortest night of the year, with two people sitting it.
</p>

{% set seasonNumber = "18" %}
{% set episodeNumber = "1" %}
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

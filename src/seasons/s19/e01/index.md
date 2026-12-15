---
layout: base.njk
title: "Episode 1"
eleventyComputed:
  description: "Chapters in Season 19, Episode 1 of {{ site.name }}."
permalink: /seasons/s19/e01/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s19/">Season 19</a></li>
    <li aria-current="page">Episode 1</li>
  </ol>
</nav>

<h1 class="page-title">Season 19 · Episode 1</h1>
<p class="page-intro">
  A custom. On a far-edge leg of the <a href="/star-rangers/lore/knarr-line/">Knarr Line</a> the first night out is the senior pilot's. After the first meal she tells the long one, which is the longest story she has, and the company's part is to correct her. <a href="/star-rangers/characters/tove-strand/">Tove Strand</a> has been keeping this one since the last leg home.
</p>
<p class="page-intro">
  There are six at a table made for eight. The sixth is the hull's passenger, <a href="/star-rangers/characters/calla-brede/">Calla Brede</a>, a Ranger of the Survey Corps with four cases and a record leaf beside her bowl. One chapter, and a whole short story: it begins with a story kept for the first night out and ends with it still being told.
</p>

{% set seasonNumber = "19" %}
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

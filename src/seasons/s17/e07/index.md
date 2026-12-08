---
layout: base.njk
title: "Episode 7"
eleventyComputed:
  description: "Chapters in Season 17, Episode 7 of {{ site.name }}."
permalink: /seasons/s17/e07/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s17/">Season 17</a></li>
    <li aria-current="page">Episode 7</li>
  </ol>
</nav>

<h1 class="page-title">Season 17 · Episode 7</h1>
<p class="page-intro">
  The closes. A sheet of particulars comes back down to the trades desk of <a href="/star-rangers/lore/antariksha/">Antariksha</a>'s bureau, where Detective <a href="/star-rangers/characters/gauri-kulkarni/">Gauri Kulkarni</a> has one line still to hold against something. The Governor answers a seam, and Commander <a href="/star-rangers/characters/kai-larsen/">Kai Larsen</a> finds the word for his file. On Halcyon, Evidence Keeper <a href="/star-rangers/characters/marit-solheim/">Marit Solheim</a> has a line in her book that must come to one of three boxes at the next bell.
</p>
<p class="page-intro">
  Two chapters, and the season's last. The first ends with a second bar on a cradle and nothing done with it. The second is told from inside <a href="/star-rangers/characters/unit-of-bay-four/">what the bay held</a>, for the first time, and ends where the season began: at the hall's instrument, at the end of a shift, with the bed free. Detective <a href="/star-rangers/characters/caetano-brandt/">Caetano Brandt</a> has one line left to read out.
</p>

{% set seasonNumber = "17" %}
{% set episodeNumber = "7" %}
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

---
layout: base.njk
title: "Episode 1"
eleventyComputed:
  description: "Chapters in Season 17, Episode 1 of {{ site.name }}."
permalink: /seasons/s17/e01/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s17/">Season 17</a></li>
    <li aria-current="page">Episode 1</li>
  </ol>
</nav>

<h1 class="page-title">Season 17 · Episode 1</h1>
<p class="page-intro">
  An ordinary case. A maintenance crate has stood on the wall of Halcyon's bonded hall for twenty-two days, held for a bearer who has not come, and it masses forty-three kilograms more than its manifest says. Every stamp is on its form. Its certificate is for a cargo-loader and is in order. Detective <a href="/star-rangers/characters/caetano-brandt/">Caetano Brandt</a> of Halcyon's bureau checks the sum, the registry and the other dock, and can say only that two figures for one object differ and that no paper he can reach is the one in error.
</p>
<p class="page-intro">
  Commander <a href="/star-rangers/characters/kai-larsen/">Kai Larsen</a> writes to both Commissioners and comes to see the machine. In an inspection bay it is asked to lift what its certificate says it lifts. One chapter, and a whole short story: it begins with a number nobody was required to measure and ends with a detective on a stool, on his own side of a line.
</p>

{% set seasonNumber = "17" %}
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

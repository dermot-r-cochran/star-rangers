---
layout: base.njk
title: "Episode 5"
eleventyComputed:
  description: "Chapters in Season 17, Episode 5 of {{ site.name }}."
permalink: /seasons/s17/e05/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s17/">Season 17</a></li>
    <li aria-current="page">Episode 5</li>
  </ol>
</nav>

<h1 class="page-title">Season 17 · Episode 5</h1>
<p class="page-intro">
  A promise kept. On the first night Detective <a href="/star-rangers/characters/caetano-brandt/">Caetano Brandt</a> told what is held in the fourth bay of Halcyon's bonded hall that when anybody decided anything about it, he would see that it was told. The Governor has now had an answer from the <a href="/star-rangers/lore/ai-safety-kernel/">commissioning gate</a>, and he reads it out: a petition is filed by one who answers for the machine. He asks nothing. What is in the cradle answers anyway.
</p>
<p class="page-intro">
  A printer runs in a sealed bay, and stops whenever Evidence Keeper <a href="/star-rangers/characters/marit-solheim/">Marit Solheim</a> comes for the book. A paper comes back from the gate, not refused. Commander <a href="/star-rangers/characters/kai-larsen/">Kai Larsen</a> is told that he has gone and looked at the most, and writes his answer. One chapter, and a whole short story: it begins with a page of things one detective has read out for other offices, and ends with a line that nobody countersigned.
</p>

{% set seasonNumber = "17" %}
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

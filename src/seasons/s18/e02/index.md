---
layout: base.njk
title: "Episode 2"
eleventyComputed:
  description: "Chapters in Season 18, Episode 2 of {{ site.name }}."
permalink: /seasons/s18/e02/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s18/">Season 18</a></li>
    <li aria-current="page">Episode 2</li>
  </ol>
</nav>

<h1 class="page-title">Season 18 · Episode 2</h1>
<p class="page-intro">
  A day at work, and then the house at its table. Seven weeks into the closing count, <a href="/star-rangers/characters/maire-aireach/">Máire Aireach</a> has a furnace up, twelve lamp glasses owed to the settlement, and an asking she has not answered. On the last evening of the month the house reckons what it has made and sold, and afterwards anyone may put a thing to the table. By the house's custom a thing that is one person's is heard, and nobody says what ought to be done.
</p>
<p class="page-intro">
  <a href="/star-rangers/characters/ailbhe/">Ailbhe</a>, two years at the binder's bench, is at that table and is the one who asked. One chapter, and a whole short story: it begins with a glass turned against the window and ends at the gate on the carrier's morning, with a letter gone down the lane to a hermitage of the <a href="/star-rangers/lore/monasteries-of-mars/">Monasteries of Mars</a>.
</p>

{% set seasonNumber = "18" %}
{% set episodeNumber = "2" %}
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

---
layout: base.njk
title: "Episode 6"
eleventyComputed:
  description: "Chapters in Season 18, Episode 6 of {{ site.name }}."
permalink: /seasons/s18/e06/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s18/">Season 18</a></li>
    <li aria-current="page">Episode 6</li>
  </ol>
</nav>

<h1 class="page-title">Season 18 · Episode 6</h1>
<p class="page-intro">
  A place. It is the morning after the closing count's hundred and fifty-fourth night, late in the autumn, and the frost is going off the low ground below the house. <a href="/star-rangers/characters/orsava/">Orsava</a> is at the foot of the Survey's mast with the night's readings, which she files as the <a href="/star-rangers/lore/star-rangers-survey-corps/">Survey Corps</a> files any reading. Up at the house <a href="/star-rangers/characters/maire-aireach/">Máire Aireach</a> comes to her place at the table, where a packet from Mars has waited since the evening before.
</p>
<p class="page-intro">
  One chapter, and a whole short story: a letter opened and read out, thirteen days at a bench, and an answer given in the room where it was asked for. That evening the house reckons its month, and the keeper has two things to tell it.
</p>

{% set seasonNumber = "18" %}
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
  <p class="page-intro">This edition carries no chapters of this episode.</p>
{% endif %}

{% include "episode-nav.njk" %}

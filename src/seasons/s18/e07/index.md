---
layout: base.njk
title: "Episode 7"
eleventyComputed:
  description: "Chapters in Season 18, Episode 7 of {{ site.name }}."
permalink: /seasons/s18/e07/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s18/">Season 18</a></li>
    <li aria-current="page">Episode 7</li>
  </ol>
</nav>

<h1 class="page-title">Season 18 · Episode 7</h1>
<p class="page-intro">
  The night, and the morning after it. It is the longest night of 2836, and the lamp in the vigil room is lit before the house has eaten. <a href="/star-rangers/characters/maire-aireach/">Máire Aireach</a> has a folder under her arm and a few sentences of her own to say before she opens it. <a href="/star-rangers/characters/ailbhe/">Ailbhe</a> has carried the book across the yard herself. <a href="/star-rangers/characters/orsava/">Orsava</a> comes in at the gate with a grey case under each arm, for the hundred and eighty-first evening and the last.
</p>
<p class="page-intro">
  Two chapters, and the season's last. The first is the night: what is said and read at lamp-lighting, the hours in the room, and a furnace kept in across the yard. The second is the morning: a line read and initialled, the book given to the day, an entry made at the foot of the Survey's mast, and a lamp glass taken out of the oven.
</p>

{% set seasonNumber = "18" %}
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

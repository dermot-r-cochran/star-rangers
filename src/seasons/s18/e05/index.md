---
layout: base.njk
title: "Episode 5"
eleventyComputed:
  description: "Chapters in Season 18, Episode 5 of {{ site.name }}."
permalink: /seasons/s18/e05/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s18/">Season 18</a></li>
    <li aria-current="page">Episode 5</li>
  </ol>
</nav>

<h1 class="page-title">Season 18 · Episode 5</h1>
<p class="page-intro">
  A visit home. It is late in the autumn, and the closing count is past its hundred and fiftieth night. <a href="/star-rangers/characters/ailbhe/">Ailbhe</a>, two years at the binder's bench of Teach na Faire, takes five days of her own and goes a day down the road to the bakehouse where she was raised. She has something to tell them: that she has asked to sit her first vigil, and has not been answered. On her last night there her mother, <a href="/star-rangers/characters/roisin/">Róisín</a>, asks her across the bench what a night of it is for.
</p>
<p class="page-intro">
  One chapter, and a whole short story: a night arrival, a question put out of love, and the road back. At the settlement below the house a packet is waiting for the keeper of the vigil, and Ailbhe carries it up the lane with her mother's loaf.
</p>

{% set seasonNumber = "18" %}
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

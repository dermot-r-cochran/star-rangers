---
layout: base.njk
title: "Episode 0"
eleventyComputed:
  description: "Chapters in Season 25, Episode 0 of {{ site.name }}."
permalink: /seasons/s25/e00/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s25/">Season 25</a></li>
    <li aria-current="page">Episode 0</li>
  </ol>
</nav>

<h1 class="page-title">Season 25 · Episode 0</h1>
<p class="page-intro">
  <em>First Postings</em>. A chorus on <a href="/star-rangers/lore/planets/thavren/">Thavren</a> keeps everything its world knows about humans, and gives it aloud. A young linguist has been sitting at the edge of its floor for more than four hundred days, with a pen and one rule: he writes down what he hears, and he does not say what it means.
</p>
<p class="page-intro">
  The story stands alone, and a reader needs nothing from any other.
</p>

{% set seasonNumber = "25" %}
{% set episodeNumber = "0" %}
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
  {% set emptyKind = "episode" %}{% include "season-empty.njk" %}
{% endif %}

{% include "episode-nav.njk" %}

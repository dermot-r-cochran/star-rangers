---
layout: base.njk
title: "Season 24"
eleventyComputed:
  description: "Episodes and chapters in Season 24 of {{ site.name }}."
permalink: /seasons/s24/
---
<nav class="chapter-breadcrumb" aria-label="Season location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li aria-current="page">Season 24</li>
  </ol>
</nav>

<h1 class="page-title">Season 24</h1>
<p class="page-intro">
  <em>The Second Showing</em>: a year in <a href="/star-rangers/lore/venice/">Venice</a>, from the early autumn of 2826, with the people who keep its houses in repair. Every opening in the city was rebuilt to the lean it had always had, so nothing in it is square, and there is always a door that will not shut or a stair that has begun to think about it. Flavia Zennaro is quick, and good at the work, and means to take an apprentice.
</p>
<p class="page-intro">
  The season opens with one ordinary job. It stands alone, and a reader needs nothing from any other.
</p>
<p class="thread-badge">Part of <a href="/star-rangers/threads/{{ (24 | threadForSeason).id }}/">{{ (24 | threadForSeason).name }}</a></p>

{% set seasonNumber = "24" %}
{% include "season-portraits.njk" %}
{% set hasSeasonChapters = false %}
{% set currentEpisode = "" %}
{% for chapter in collections.chapters %}
  {%- if (chapter.data.season ~ "") == seasonNumber -%}
    {%- if not hasSeasonChapters %}{% set hasSeasonChapters = true %}{% endif -%}
    {%- set episodeValue = chapter.data.episode ~ "" -%}
    {%- if episodeValue != currentEpisode -%}
      {%- if currentEpisode %}</ul></div>{% endif -%}
      {%- set currentEpisode = episodeValue -%}
      <div class="season-block">
        <h2 class="season-block__title">
          <a href="/star-rangers/seasons/s24/e{{ chapter.data.episode | zeroPad }}/">Episode {{ chapter.data.episode }}</a>
        </h2>
        <ul class="chapter-list" role="list">
    {%- endif -%}
          <li class="chapter-list__item">
            <a href="/star-rangers{{ chapter.url }}">
              <span class="chapter-list__code">{{ chapter.data.id | upper }}</span>
              <span class="chapter-list__title">{{ chapter.data.title }}</span>{%- set mins = chapter | readingMinutes -%}{% if mins %}<span class="chapter-list__time">about {{ mins }} min</span>{% endif %}
              {%- if chapter.data.location -%}
              <span class="chapter-list__loc">{{ chapter.data.location }}</span>
              {%- endif -%}
            </a>
          </li>
  {%- endif -%}
{% endfor %}
{% if hasSeasonChapters %}
  </ul></div>
{% else %}
  {% set emptyKind = "season" %}{% include "season-empty.njk" %}
{% endif %}

{% include "season-nav.njk" %}

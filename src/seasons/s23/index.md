---
layout: base.njk
title: "Season 23"
eleventyComputed:
  description: "Episodes and chapters in Season 23 of {{ site.name }}."
permalink: /seasons/s23/
---
<nav class="chapter-breadcrumb" aria-label="Season location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li aria-current="page">Season 23</li>
  </ol>
</nav>

<h1 class="page-title">Season 23</h1>
<p class="page-intro">
  <em>The Humans File</em>: a short season, one episode of four chapters, and the first told from inside the <a href="/star-rangers/lore/cerebraun-hegemony/">Cerebraun Hegemony</a>. The Hegemony keeps a standing reading on humans. It calls them the descendants of predators, gives them four words, and places the last of the violence about three centuries back. In the late summer of 2829 a classifier of its survey service asks leave to finish that file, and is posted to <a href="/star-rangers/lore/halyx-relay-station/">Halyx Relay Station</a>, where the nearest humans are.
</p>
<p class="page-intro">
  The season stays at Halyx and stays with two <a href="/star-rangers/lore/cerebraun/">Cerebraun</a>: the classifier, who has never met a human, and the Administrator-Voice whose office must attest whatever the classifier files. Every human in it is seen from outside. It stands alone, and a reader needs nothing from any other season. A reader who knows Season 3 will know the station and one officer's slate.
</p>
<p class="thread-badge">Part of <a href="/star-rangers/threads/{{ (23 | threadForSeason).id }}/">{{ (23 | threadForSeason).name }}</a></p>

{% set seasonNumber = "23" %}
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
          <a href="/star-rangers/seasons/s23/e{{ chapter.data.episode | zeroPad }}/">Episode {{ chapter.data.episode }}</a>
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

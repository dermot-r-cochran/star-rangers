---
layout: base.njk
title: "Season 25"
eleventyComputed:
  description: "Episodes and chapters in Season 25 of {{ site.name }}."
permalink: /seasons/s25/
---
<nav class="chapter-breadcrumb" aria-label="Season location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li aria-current="page">Season 25</li>
  </ol>
</nav>

<h1 class="page-title">Season 25</h1>
<p class="page-intro">
  <em>Somebody to Come To</em>: the second season of Young Star Rangers, from the autumn of 2829. It is about first postings again, a long way from the hatch on Eden's ring, and about people whose training has taught them to wait.
</p>
<p class="page-intro">
  The season opens with two stories: one on <a href="/star-rangers/lore/planets/thavren/">Thavren</a>, and one at <a href="/star-rangers/lore/callisto-station/">Callisto Station</a>, where a survey craft is about to leave. Episodes 1 to 7 go with the craft, the <a href="/star-rangers/lore/made-fast/"><em>Made Fast</em></a>, out to the swarm that trails Jupiter, where it has twelve buoys to set. No prior reading is required.
</p>
<p class="thread-badge">Part of <a href="/star-rangers/threads/{{ (25 | threadForSeason).id }}/">{{ (25 | threadForSeason).name }}</a></p>

{% set seasonNumber = "25" %}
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
          <a href="/star-rangers/seasons/s25/e{{ chapter.data.episode | zeroPad }}/">Episode {{ chapter.data.episode }}</a>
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

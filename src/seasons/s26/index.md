---
layout: base.njk
title: "Season 26"
eleventyComputed:
  description: "Episodes and chapters in Season 26 of {{ site.name }}."
permalink: /seasons/s26/
---
<nav class="chapter-breadcrumb" aria-label="Season location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li aria-current="page">Season 26</li>
  </ol>
</nav>

<h1 class="page-title">Season 26</h1>
<p class="page-intro">
  <em>There Were to Be Others</em>: one Martian year in <a href="/star-rangers/lore/stand-one/">Stand One</a>, from the leaf-out of October 2826. It is a wood of oak under the roof of a sealed rift, and the air in it does not move. At the far end the crowns have begun to die back. <a href="/star-rangers/characters/edda-fernhaugh/">Edda Fernhaugh</a> can show where the trouble is, tree by tree, and will not say what it is until she can show that too.
</p>
<p class="page-intro">
  The season opens with a custom, the yearly walk from the lock to the far wall. It stands alone, and a reader needs nothing from any other.
</p>
<p class="thread-badge">Part of <a href="/star-rangers/threads/{{ (26 | threadForSeason).id }}/">{{ (26 | threadForSeason).name }}</a></p>

{% set seasonNumber = "26" %}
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
          <a href="/star-rangers/seasons/s26/e{{ chapter.data.episode | zeroPad }}/">Episode {{ chapter.data.episode }}</a>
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

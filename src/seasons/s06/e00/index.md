---
layout: base.njk
title: "Episode 0"
eleventyComputed:
  description: "Chapters in Season 6, Episode 0 of {{ site.name }}."
permalink: /seasons/s06/e00/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s06/">Season 6</a></li>
    <li aria-current="page">Episode 0</li>
  </ol>
</nav>

<h1 class="page-title">Season 6 · Episode 0</h1>
<p class="page-intro">
  Three side-lights before the season, each a short story of its own and each introducing some of Season 6's
  people. They are listed in their numbered order, not the order they happened, so each line carries its date.
</p>
<p class="page-intro">
  The first is the six days after Dock Seven, seen from two desks a long way from it. The line's notice reaches the
  fold-approach post that was Shepherd's first command, and its Chief Ranger, Emeka Lindahl, sends it on, as it stands,
  to the one officer no line would think to tell: Galen Kane, the Frontier Corps Chief she kept as an adviser, whom
  she once asked when leaving is the correct order. Nobody in it was there, and nobody in it knows more than a
  notice and an open log can carry.
</p>
<p class="page-intro">
  The second is undated: a liability board at Threshold Station, where Suvra Kel testifies to one warmth at an
  interlock and the Archivist, Sen's three, keeps the record. The third falls in the same autumn as Dock Seven, in
  a council house on Tír na nÓg, where an order is read to Shepherd and her mother, Órla, has come down from the
  uplands to hear it.
</p>

{% set seasonNumber = "6" %}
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
  <p class="page-intro">This edition carries no chapters of this episode.</p>
{% endif %}

{% include "episode-nav.njk" %}

---
layout: base.njk
title: "Episode 6"
eleventyComputed:
  description: "Chapters in Season 17, Episode 6 of {{ site.name }}."
permalink: /seasons/s17/e06/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s17/">Season 17</a></li>
    <li aria-current="page">Episode 6</li>
  </ol>
</nav>

<h1 class="page-title">Season 17 · Episode 6</h1>
<p class="page-intro">
  A first looking. An examiner of the <a href="/star-rangers/lore/ai-safety-kernel/">commissioning gate</a> looks at a new machine on three days, and the first is made before the machine has ever run. On <a href="/star-rangers/lore/antariksha/">Antariksha</a>, Examiner <a href="/star-rangers/characters/nazira-kadowaki/">Nazira Kadowaki</a> makes it on a tender that a foundry line has wanted since the autumn, while four people carry a reel out past her by hand. The next call on her round is Halcyon, where the thing she is directed to look at has already run.
</p>
<p class="page-intro">
  Detective <a href="/star-rangers/characters/caetano-brandt/">Caetano Brandt</a> answers for the lines he signed and is sent out for the rest. One chapter, and a whole short story: it begins with a reader laid against a frame that has done nothing yet, and ends with four hundred kilograms on a plate that nobody has asked anything to lift.
</p>

{% set seasonNumber = "17" %}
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

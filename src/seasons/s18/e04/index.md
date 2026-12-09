---
layout: base.njk
title: "Episode 4"
eleventyComputed:
  description: "Chapters in Season 18, Episode 4 of {{ site.name }}."
permalink: /seasons/s18/e04/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s18/">Season 18</a></li>
    <li aria-current="page">Episode 4</li>
  </ol>
</nav>

<h1 class="page-title">Season 18 · Episode 4</h1>
<p class="page-intro">
  A road, and a hill at the end of it. It is the middle of the autumn, and the closing count is past its hundred and twentieth night. <a href="/star-rangers/characters/maire-aireach/">Máire Aireach</a>, the keeper of the vigil, walks a day west with a lamp glass on her back to Cnoc na mBeach, where a man who read instruments for thirty-one years now keeps bees. She has a question for him. He has a row of hives to close down for the winter, and something that he does at the stand at dusk.
</p>
<p class="page-intro">
  One chapter, and a whole short story: a day out, a night on the hill, and a day home. While the keeper is away a grey folder comes to <a href="/star-rangers/characters/ailbhe/">Ailbhe</a>'s bench at the bindery for a new tie. The keeper is home by lamp-lighting, with a line waiting for her initials.
</p>

{% set seasonNumber = "18" %}
{% set episodeNumber = "4" %}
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

---
layout: base.njk
title: "Episode 1"
eleventyComputed:
  description: "Chapters in Season 21, Episode 1 of {{ site.name }}."
permalink: /seasons/s21/e01/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s21/">Season 21</a></li>
    <li aria-current="page">Episode 1</li>
  </ol>
</nav>

<h1 class="page-title">Season 21 · Episode 1</h1>
<p class="page-intro">
  A file. A <a href="/star-rangers/lore/star-rangers-survey-corps/">Survey Corps</a> mapping pass named a light world for its stems, described the large animals of its crowns in one word, logged heat kept on bare rock, and asked for a contact party. On the last morning aboard the <em>Long Baseline</em> the survey lead reads its page once more, and then flies the party down.
</p>
<p class="page-intro">
  One chapter, and a whole short story: it begins with a page somebody else signed and ends with a line the survey lead enters last, on the first night, while a voice from the stems goes on and nobody answers it.
</p>

{% set seasonNumber = "21" %}
{% set episodeNumber = "1" %}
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

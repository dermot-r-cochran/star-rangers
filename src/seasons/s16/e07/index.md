---
layout: base.njk
title: "Episode 7"
eleventyComputed:
  description: "Chapters in Season 16, Episode 7 of {{ site.name }}."
permalink: /seasons/s16/e07/
---
<nav class="chapter-breadcrumb" aria-label="Episode location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li><a href="/star-rangers/seasons/s16/">Season 16</a></li>
    <li aria-current="page">Episode 7</li>
  </ol>
</nav>

<h1 class="page-title">Season 16 · Episode 7</h1>
<p class="page-intro">
  The season's close, and the thread's. Above, it is the last shift. Aravena picks a stone, the size of two hands, and knocks, and is answered at once, as on every shift. Then there is a junction to carry up, a third shelf to seal, three counts to close and one more page of the log to write, in the form the log has always had. Ferrant asks for one line more on it.
</p>
<p class="page-intro">
  Below, Stone-First-Who-Waited goes up to the line before the working time, and the up-people's loud does not come down. The warm lies still for it, all but one. Then the warm argues it, Went-Round goes round stopping, a long telling is put together a piece at a time, and something said of the newest one goes round. Two chapters, one from each side of the line, as the thread has always been told; a reader who starts here has a whole short story, and a reader who began with <a href="/star-rangers/seasons/s11/e01/s11e01c01/">Nobody Looked Up</a> may want to read that one again afterwards.
</p>

{% set seasonNumber = "16" %}
{% set episodeNumber = "7" %}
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
